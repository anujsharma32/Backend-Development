# Lecture 29: Testing and Debugging Django Applications


This runnable teaching project includes:
- JSON health endpoint test
- Student list and detail API endpoints
- Student model and isolated database tests
- 404 test for missing student
- External HTTP helper with timeout handling
- Mock-based success and timeout tests
- Logging examples
- Command reference and intentional-defect debugging exercise


## Quick start

1. Read `COMMANDS.md`.
2. Create a virtual environment and install requirements.
3. Run migrations.
4. Run `python manage.py test`.
5. Run the development server and try the endpoints.


**Important:** The external-service helper uses `https://example.com/api/items/...` as a demonstration URL, not a real API. Its behavior is mocked in tests, so tests do not make network calls.
