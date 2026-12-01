# Theory Experiment 12: Testing and Debugging Django Applications

## 1. Aim
To study and implement automated unit testing, API integration testing, HTTP mocking, and structured logging/debugging workflows in a Django web application (`lecture29_django_testing`).

## 2. Objectives
- To configure a modular Django testing project (`lecture29_django_testing`) with a `students` application and SQLite database.
- To build JSON API views (`health_check`, `student_list`, `student_detail`, `external_data_view`) with explicit status codes (`200`, `404`, `503`).
- To write isolated database test cases using `django.test.TestCase` and Django's built-in test `client`.
- To isolate external HTTP dependencies (`requests.get`) during testing using `unittest.mock.patch` inside `SimpleTestCase`.
- To apply Python's `logging` module and Django CLI commands (`check`, `test -v 2`, `--failfast`) for debugging defects.

## 3. Requirements
- **Language**: Python 3
- **Framework & Libraries**: `Django>=5.2,<6.0`, `requests>=2.31` (defined in `requirements.txt`)
- **Database**: SQLite 3 (`db.sqlite3`)
- **Tools**: Visual Studio Code, Terminal / CLI, cURL

## 4. Theory
Automated testing and observability are essential for maintaining reliable Django backends:
1. **`TestCase` vs `SimpleTestCase`**:
   - `django.test.TestCase` wraps each test method in a database transaction and creates a fresh isolated test database, making it ideal for testing models and ORM-backed views (`StudentAPITest`).
   - `django.test.SimpleTestCase` skips database setup, making it fast for pure unit tests and mocked service tests (`ExternalServiceTest`).
2. **Mocking External APIs (`unittest.mock.patch`)**:
   External HTTP calls introduce flakiness and latency in test suites. By patching `students.utils.requests.get`, tests deterministically simulate both successful JSON payloads and `requests.Timeout` failures offline.
3. **Structured Logging & Debugging**:
   Using `logging.getLogger(__name__)` records diagnostic events (`logger.info`, `logger.warning`, `logger.error`) without polluting standard output, while `manage.py test --failfast` stops immediately on assertion mismatches.

## 5. Implementation
The experiment files reside in `Theory/lecture29/`:
1. **Model ([students/models.py](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/lecture29/students/models.py))**:
   Defines `Student` with `name = models.CharField(max_length=100)` and `email = models.EmailField(unique=True)`.
2. **External Service Helper ([students/utils.py](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/lecture29/students/utils.py))**:
   Implements `get_external_data(item_id)` with a 5-second timeout (`timeout=5`), catching `requests.Timeout` and `requests.RequestException` and returning structured `{"data": ..., "error": ...}` dictionaries.
3. **API Views ([students/views.py](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/lecture29/students/views.py))**:
   - `health_check`: returns `{"status": "ok"}` (`200`).
   - `student_list`: returns `{"students": list(Student.objects.values("id", "name", "email"))}` (`200`).
   - `student_detail`: logs lookup via `logger.info`, returns student JSON (`200`) or `{"error": "Student not found"}` (`404`).
   - `external_data_view`: delegates to `get_external_data(item_id)` and returns `503` on error or `200` on success.
4. **URL Routing ([lecture29_django_testing/urls.py](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/lecture29/lecture29_django_testing/urls.py))**:
   Maps `api/health/`, `api/students/`, `api/students/<int:student_id>/`, and `api/external/<int:item_id>/`.
5. **Automated Test Suite ([students/tests.py](file:///Users/anujsharma/Desktop/Backend/Backend-Development/Theory/lecture29/students/tests.py))**:
   - `StudentAPITest` (4 tests): `test_health_endpoint`, `test_student_list_returns_students`, `test_student_detail_returns_record`, `test_unknown_student_returns_404`.
   - `ExternalServiceTest` (2 mocked tests): `test_timeout_returns_safe_error`, `test_success_returns_data`.

## 6. Procedure
1. Navigate to `Theory/lecture29/` and activate a Python virtual environment:
   ```bash
   cd Theory/lecture29
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Prepare migrations and run system checks:
   ```bash
   python manage.py makemigrations students
   python manage.py migrate
   python manage.py check
   ```
3. Run the full test suite and targeted test classes:
   ```bash
   python manage.py test -v 2
   python manage.py test students.tests.StudentAPITest
   python manage.py test students.tests.ExternalServiceTest
   ```
4. Perform the debugging exercise from `COMMANDS.md` by temporarily changing `health_check` status from `200` to `201`, running `test_health_endpoint` to inspect the assertion failure, and restoring `200`.

## 7. Expected Results
- `StudentAPITest` validates HTTP status codes (`200` and `404`) and JSON payloads against an isolated test SQLite database.
- `ExternalServiceTest` passes completely offline by mocking `students.utils.requests.get` to simulate both `200` data responses and `requests.Timeout` exceptions.
- The debugging workflow demonstrates how focused test execution (`--failfast` and single-method targeting) isolates regressions rapidly.

## 8. Learning Outcomes
- Learned how to structure unit and integration tests in Django using `TestCase` and `SimpleTestCase`.
- Applied `unittest.mock.patch` to test external HTTP timeout handling deterministically.
- Implemented defensive error handling (`404`, `503`) and Python `logging` in Django views and utilities.

## 9. Conclusion
Theory Experiment 12 demonstrates how automated testing, mocking, and structured logging improve reliability and speed up defect isolation in Django REST APIs.

## 10. Viva Questions
**Q1: Why does `ExternalServiceTest` inherit from `SimpleTestCase` instead of `TestCase`?**  
**Ans:** `ExternalServiceTest` tests `get_external_data`, which makes mocked HTTP calls and does not touch the database. `SimpleTestCase` avoids creating and tearing down a test database, making those tests faster.

**Q2: Why do we mock `students.utils.requests.get` in unit tests?**  
**Ans:** Patching `requests.get` removes external network dependencies, prevents slow or flaky tests, and lets us deterministically simulate edge cases like `requests.Timeout`.

**Q3: What is the difference between `404` and `503` in `students/views.py`?**  
**Ans:** `404 Not Found` is returned by `student_detail` when a requested student ID does not exist in the database, whereas `503 Service Unavailable` is returned by `external_data_view` when the upstream external HTTP service fails or times out.
