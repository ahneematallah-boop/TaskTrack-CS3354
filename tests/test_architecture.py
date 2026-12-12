"""Architecture conformance tests for the layered style chosen in ADR-001.

Oracle source: docs/adr/ADR-001-layered-architecture.md, rules R1-R5.
These tests read the source code; they do not start the server.
"""
import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SQL = re.compile(r"\b(SELECT\b.*\bFROM|INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM|PRAGMA\s+\w+|BEGIN\s+IMMEDIATE)\b",
                 re.IGNORECASE | re.DOTALL)


def tree(relative):
    return ast.parse((ROOT / relative).read_text(), filename=relative)


def imported_modules(module):
    names = set()
    for node in ast.walk(module):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            names.add(base)
            names.update(f"{base}.{alias.name}" for alias in node.names)
    return names


def string_literals(module):
    return [node.value for node in ast.walk(module) if isinstance(node, ast.Constant) and isinstance(node.value, str)]


def attribute_calls(module, owner):
    """Return names called as owner.<name>(...)."""
    return {node.func.attr for node in ast.walk(module)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name) and node.func.value.id == owner}


class LayeredArchitectureTest(unittest.TestCase):
    def test_r1_sql_lives_only_in_the_data_access_layer(self):
        for relative in ("backend/app.py", "backend/service.py"):
            offenders = [text for text in string_literals(tree(relative)) if SQL.search(text)]
            self.assertEqual(offenders, [], f"{relative} contains SQL; move it to backend/storage.py")
        self.assertTrue(any(SQL.search(text) for text in string_literals(tree("backend/storage.py"))))

    def test_r2_http_adapter_calls_storage_only_to_initialize(self):
        self.assertEqual(attribute_calls(tree("backend/app.py"), "storage"), {"initialize"})

    def test_r3_service_never_opens_the_database_directly(self):
        service = tree("backend/service.py")
        self.assertNotIn("backend.storage.database", imported_modules(service))
        self.assertNotIn("database", attribute_calls(service, "storage"))
        self.assertNotIn("sqlite3", imported_modules(service))

    def test_r4_dependencies_point_downward_only(self):
        self.assertFalse({"backend.app", "flask.request"} & imported_modules(tree("backend/service.py")))
        storage_imports = imported_modules(tree("backend/storage.py"))
        self.assertFalse({"backend.app", "backend.service", "backend", "flask.request"} & storage_imports)

    def test_r5_browser_reaches_backend_only_through_one_api_client(self):
        source = (ROOT / "frontend/app.js").read_text()
        self.assertEqual(len(re.findall(r"\bfetch\(", source)), 1, "use the single api() client in frontend/app.js")
        self.assertIn('fetch("/api" + path', source)
        self.assertNotRegex(source, r"https?://(127\.0\.0\.1|localhost):5000")
        self.assertNotRegex(source, r"\.innerHTML\s*=")


if __name__ == "__main__":
    unittest.main()
