\# P3 Testing and Quality Evidence

\*\*Project:\*\* TaskTrack-CS3354  

\*\*Team Member:\*\* Jacqueline Rodriguez  

\*\*Date:\*\* December 10, 2026



\## 1. Testing Environment and Independent Setup



Individually, I have downloaded the TaskTrack project from our team’s GitHub repository and installed/configured it on my Windows PC.



My testing environment includes the following:



\- OS: Windows

\- Python Version: 3.12.10

\- Virtual Environment: Python `.venv`

\- Backend Framework: Flask

\- Database: SQLite

\- Testing framework: Python `unittest`



I have unzipped the downloaded file and configured Python virtual environment and installed the backend dependencies via `requirements.txt`. I have also installed `tzdata` as my tests need timezone information.



I have run the backend integration tests via Command Prompt.



In running the original test suite, I faced occasional Windows file access error while removal of the temporary SQLite database file. In order to further investigate the issue, I have created an independent testing copy of the test file and named it `test\_backend\_windows.py` without altering the original test file.



Testing file includes explicitly closed connection of the SQLite in the storage failure test as well as garbage collection prior to removal of the temporary directory.



\## 2. Test Partitions



We have tested various valid, invalid and boundary input types in the backend integration tests.



| Test Partition       | Categories                      |

| -------------------- | ------------------------------- |

| Course Management    | Valid course renaming;         Restrictive course deletion; Successful course deletion after removing all assignments in that course  |

| Assignment Management| Valid creation, editing, deleting and changing status of assignments          |

| Input validation     | Invalid empty title;    Invalid id;     Invalid date; wrong type and unsupported fields              |

| Deadline Handling    | Valid boundary deadlines;    Overdue assignments; Daylight saving time and assignment order              |

| Dashboard           | Empty dashboard;     pending and complete count; overdue count and filtering            |

| Database Persistence | Saving the state of the assignment status and reloading the same from database after application restart           |

| Error Handling       | Simulation of database failure;     transaction rollback; and unavailable storage             |

| Security            | Invalid JSON data;         Unsupported content types; suspect input;     invalid host and invalid origin           |



Above ensures that our TaskTrack system can handle both valid user actions and invalid user inputs.



\## 3. Oracle Sources



An oracle is a source which provides the expected result of the output of the actual software. It validates if the actual output of the software matches the expected.



In the process of backend verification, the oracle sources used in our test are as follows:



\*\*API Response Expectations\*\*: Comparison between the actual HTTP status codes and expected response of 200, 201, 204, 400, 403, 404, 409, 413, 415, and 503



\*\*Database State\*\*: Validation of correct creation, updation, deletion and retention of assignments and courses



\*\*Business Rules\*\*:   There are no courses that can be deleted as long as there are any assignments in that course;   Assignments require a delete confirmation message;   There is no invalid edit which changes any existing record



\*\*Fixed Testing Clock\*\*: Tests with fixed date and time in order to verify overdue assignments and handling of Daylight saving time



\*\*Expected error responses\*\*:   Tests which validate invalid requests or simulation of storage failure and returns error responses



Above expected outcome is verified via assertions in backend tests.



\## 4. Test Execution and Results



Running the original test suite using below command:



`python -m unittest discover -s tests -p test\_backend.py -v`



Completed with occasional Windows errors in cleaning up temporary SQLite database.



Error is :



`PermissionError: \[WinError 32]`



The above error happened because my Python program was trying to delete the temporary SQLite database file which is open somewhere.



As part of investigation, I have created independent tests and created a local testing copy of the file.



Then, I have executed below command:



`python -m unittest tests/test\_backend\_windows.py -v`



Completed successfully.



\*\*Final recorded results\*\*:  



\- Number of tests run: 10

\- Tests passed: 10

\- Tests errored: 0

\- Tests failed: 0

\- Run Time: 0.248 seconds



From above execution, all 10 backend integration tests have been passed.



In the storage failure test, the intentional errors are generated while simulating the database failure.   Above error log does not make the test fail.



Test results transcript is stored at: 



`docs/p3/jacqueline-test-results.txt`



\## 5. Limitations and Recommendations



\- \*\*Temporary SQLite database file removal issue\*\*:   Above original test suite provides occasional Windows file access errors while deleting the temporary SQLite database file.   The above local testing copy is successfully executed, but this does not assure that the original test suite will pass consistently on Windows



\- \*\*Differences between test environments\*\*:   Test result differs based on the testing environment due to file handling differences, dependency issue and SQLite connection issue.



\- \*\*Testing scope\*\*:   As part of my independent verification test, I have restricted to only backend integration tests. This test does not assure that the frontend browser interaction tests have been carried out too.



Recommendations:



1\. Closing of SQLite connection explicitly before the deletion of temporary database file.

2\. Consistent execution of the above original test suite both on Windows and Linux.

3\. Include the timezone dependency in setup instructions wherever needed.

4\. Continuation of frontend verification test to validate complete end-to-end workflow.



\## 6. Conclusion



Via my independent test, I have verified that TaskTrack’s ten backend integration tests can be successfully executed on Windows via local testing copy with extra database file removal logic.



Tests include the assignment management, course management, input validation, deadline calculation, dashboard handling, database persistence, security and error handling.



The above investigation reveals that there is an issue in the test which can happen while cross-platform testing of TaskTrack on temporary SQLite database removal on Windows.

