"""Application-service layer: validation, deadline policy and dashboard rules.

Layer rule (ADR-001): this module holds no SQL and never opens the database.
It reads and writes only through backend.storage.
"""
import re
from datetime import date, datetime, time, timezone
from zoneinfo import ZoneInfo

from flask import current_app

from backend import storage


class ApiError(Exception):
    def __init__(self, code, message, status=400, fields=None):
        self.code, self.message, self.status = code, message, status
        self.fields = fields or {}


def invalid(field, message):
    raise ApiError("validation_error", "Check the highlighted fields.", fields={field: message})


def payload(data, allowed, required=()):
    if not isinstance(data, dict):
        raise ApiError("invalid_json", "Send a JSON object.")
    for field in data.keys() - set(allowed):
        invalid(field, "Unknown field.")
    for field in required:
        if field not in data:
            invalid(field, "Required field.")
    return data


def text(data, field, maximum, required=False):
    value = data.get(field, "")
    if not isinstance(value, str):
        invalid(field, "Must be text.")
    value = value.strip()
    if required and not value:
        invalid(field, "Required field.")
    if len(value) > maximum:
        invalid(field, f"Use at most {maximum} characters.")
    return value


def health():
    storage.check()
    return {"status": "ok", "mode": "single-user", "timezone": current_app.config["TIMEZONE"]}


def course(identifier):
    row = storage.find_course(identifier)
    if row is None:
        raise ApiError("not_found", "Record no longer exists. Refresh the list.", 404)
    return row


def courses():
    return storage.list_courses()


def course_values(data):
    payload(data, {"name", "code"}, {"name"})
    return text(data, "name", 120, True), text(data, "code", 30)


def create_course(data):
    return course(storage.insert_course(*course_values(data)))


def update_course(identifier, data):
    course(identifier)
    storage.update_course(identifier, *course_values(data))
    return course(identifier)


def deadline(data):
    raw_date, raw_time = data.get("due_date"), data.get("due_time")
    try:
        if not isinstance(raw_date, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw_date):
            raise ValueError
        parsed_date = date.fromisoformat(raw_date)
    except ValueError:
        invalid("due_date", "Use a valid calendar date: YYYY-MM-DD.")
    if raw_time is not None and (not isinstance(raw_time, str) or not re.fullmatch(r"\d{2}:\d{2}", raw_time)):
        invalid("due_time", "Use HH:MM or null for 23:59.")
    try:
        parsed_time = time.fromisoformat(raw_time or "23:59")
    except ValueError:
        invalid("due_time", "Use a valid 24-hour time: HH:MM.")
    zone = ZoneInfo(current_app.config["TIMEZONE"])
    local = datetime.combine(parsed_date, parsed_time, zone)
    utc = local.astimezone(timezone.utc)
    if utc.astimezone(zone).replace(tzinfo=None) != local.replace(tzinfo=None):
        invalid("due_time", "This local time does not exist because of a clock change.")
    return utc.isoformat().replace("+00:00", "Z")


def assignment_values(data):
    payload(data, {"title", "course_id", "description", "due_date", "due_time", "task_type"},
            {"title", "course_id", "due_date"})
    title = text(data, "title", 200, True)
    course_id = data["course_id"]
    if type(course_id) is not int or course_id < 1:
        invalid("course_id", "Select an existing course.")
    if storage.find_course(course_id) is None:
        invalid("course_id", "Select an existing course.")
    deadline(data)
    task_type = data.get("task_type", "Assignment")
    if task_type not in ("Assignment", "Quiz", "Exam"):
        invalid("task_type", "Choose Assignment, Quiz, or Exam.")
    return (course_id, title, text(data, "description", 5000), data["due_date"],
            data.get("due_time"), task_type)


def create_assignment(data):
    return assignment(storage.insert_assignment(*assignment_values(data)))


def update_assignment(identifier, data):
    assignment(identifier)
    storage.update_assignment(identifier, *assignment_values(data))
    return assignment(identifier)


def now():
    return current_app.config["NOW"]().astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def present(row, evaluated_at):
    row = dict(row)
    row["due_at"] = deadline(row)
    row["overdue"] = row["status"] == "Pending" and datetime.fromisoformat(row["due_at"]) < datetime.fromisoformat(evaluated_at)
    return row


def assignment(identifier):
    row = storage.find_assignment(identifier)
    if row is None:
        raise ApiError("not_found", "Assignment no longer exists. Refresh the list.", 404)
    return present(row, now())


def assignments(course_id=None, status=None, evaluated_at=None):
    if status not in (None, "Pending", "Completed", "Overdue"):
        invalid("status", "Choose Pending, Completed, or Overdue.")
    if course_id is not None:
        if not re.fullmatch(r"[1-9]\d*", course_id):
            invalid("course_id", "Use a positive course ID.")
        course_id = int(course_id)
        course(course_id)
    clock = evaluated_at or now()
    rows = storage.list_assignments()
    result = [present(row, clock) for row in rows]
    result = [row for row in result if (course_id is None or row["course_id"] == course_id)
              and (status is None or row["status"] == status or (status == "Overdue" and row["overdue"]))]
    return sorted(result, key=lambda row: (row["due_at"], row["title"].casefold(), row["id"]))


def set_status(identifier, data):
    payload(data, {"status"}, {"status"})
    if data["status"] not in ("Pending", "Completed"):
        invalid("status", "Choose Pending or Completed.")
    assignment(identifier)
    storage.set_assignment_status(identifier, data["status"])
    return assignment(identifier)


def require_confirmation(confirmed):
    if confirmed != "true":
        raise ApiError("confirmation_required", "Confirm deletion before sending confirmed=true.")


def delete_course(identifier, confirmed):
    require_confirmation(confirmed)
    course(identifier)
    if not storage.delete_course_if_empty(identifier):
        raise ApiError("conflict", "Course still has assignments. Move or delete them first.", 409)


def delete_assignment(identifier, confirmed):
    require_confirmation(confirmed)
    assignment(identifier)
    storage.delete_assignment(identifier)


def dashboard():
    clock = now()
    rows = assignments(evaluated_at=clock)
    pending = [row for row in rows if row["status"] == "Pending"]
    return {"pending": len(pending), "completed": len(rows) - len(pending),
            "overdue": sum(row["overdue"] for row in pending),
            "next_due": pending[:5], "evaluated_at": clock,
            "timezone": current_app.config["TIMEZONE"]}
