from unittest.mock import patch
import requests
from django.test import TestCase, SimpleTestCase
from django.urls import reverse
from .models import Student
from .utils import get_external_data



class StudentAPITest(TestCase):
    def test_health_endpoint(self):
        response = self.client.get(reverse("health-check"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_student_list_returns_students(self):
        Student.objects.create(name="Aarav", email="aarav@example.com")
        response = self.client.get(reverse("student-list"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()["students"]), 1)
        self.assertEqual(response.json()["students"][0]["name"], "Aarav")

    def test_student_detail_returns_record(self):
        student = Student.objects.create(name="Aarav", email="aarav@example.com")
        response = self.client.get(reverse("student-detail", kwargs={"student_id": student.id}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Aarav")

    def test_unknown_student_returns_404(self):
        response = self.client.get(reverse("student-detail", kwargs={"student_id": 9999}))
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["error"], "Student not found")


class ExternalServiceTest(SimpleTestCase):
    @patch("students.utils.requests.get")
    def test_timeout_returns_safe_error(self, mock_get):
        mock_get.side_effect = requests.Timeout
        result = get_external_data(1)
        self.assertIsNone(result["data"])
        self.assertEqual(result["error"], "External service timed out")

    @patch("students.utils.requests.get")
    def test_success_returns_data(self, mock_get):
        mock_get.return_value.json.return_value = {"name": "Aarav"}
        mock_get.return_value.raise_for_status.return_value = None
        result = get_external_data(1)
        self.assertEqual(result["data"]["name"], "Aarav")
        self.assertIsNone(result["error"])
