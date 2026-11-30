# Lecture 29 – Commands (macOS / Linux)

Run commands from inside the extracted `lecture29_django_testing` folder (the folder containing `manage.py`).

## 1. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install packages
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3. Create database tables
```bash
python manage.py makemigrations students
python manage.py migrate
```

## 4. Run Django checks
```bash
python manage.py check
```

## 5. Run all tests
```bash
python manage.py test
```

## 6. Run tests with verbose output / fail fast
```bash
python manage.py test -v 2
python manage.py test --failfast
```

## 7. Run selected tests
```bash
python manage.py test students.tests.StudentAPITest
python manage.py test students.tests.StudentAPITest.test_health_endpoint
python manage.py test students.tests.ExternalServiceTest
```

## 8. Start development server
```bash
python manage.py runserver
```

## 9. Try API endpoints (in another terminal)
```bash
curl http://127.0.0.1:8000/api/health/
curl http://127.0.0.1:8000/api/students/
curl http://127.0.0.1:8000/api/students/1/
```

## 10. Create a sample student using Django shell
```bash
python manage.py shell
```
Then type:
```python
from students.models import Student
Student.objects.create(name="Aarav", email="aarav@example.com")
exit()
```

## 11. Debugging exercise (optional)
In `students/views.py`, temporarily change the health-check response status from `200` to `201`:
```python
return JsonResponse({"status": "ok"}, status=201)
```
Run:
```bash
python manage.py test students.tests.StudentAPITest.test_health_endpoint
```
Observe the assertion failure, restore `200`, and rerun the focused test and then the full suite.

## 12. Django Debug Toolbar (optional local-only tool)
```bash
pip install django-debug-toolbar
```
Follow the package's current installation instructions before enabling it. Do not expose the toolbar on a public production site.
