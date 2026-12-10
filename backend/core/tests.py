from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from unittest.mock import patch, MagicMock

from .models import Patient, Prescription
from datetime import date
from django.urls import reverse

# Create your tests here.

class LoginTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.user = User.objects.create_user(
            username="test@example.com",
            email="test@example.com",
            password="Password123!"
        )

    def test_valid_login(self):
        response = self.client.post(
            "/login/",
            {
                "email": "test@example.com",
                "password": "Password123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("token", response.data)

    def test_invalid_login(self):
        response = self.client.post(
            "/login/",
            {
                "email": "wrong@example.com",
                "password": "Password123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 401)



class SignupTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        User.objects.create_user(
            username="existing@example.com",
            email="existing@example.com",
            password="Password123!"
        )

    def test_duplicate_email_signup(self):
        response = self.client.post(
            "/signup/",
            {
                "first_name": "Bob",
                "last_name": "Smith",
                "dob": "2000-01-01",
                "phone": "5551234567",
                "email": "existing@example.com",
                "password": "Password123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 400)

    def test_signup_links_patient(self):

        Patient.objects.create(
            first_name="Jane",
            last_name="Doe",
            date_of_birth="2000-01-01",
            phone_number="5551234567"
        )

        response = self.client.post(
            "/signup/",
            {
                "first_name": "Jane",
                "last_name": "Doe",
                "dob": "2000-01-01",
                "phone": "5551234567",
                "email": "jane@example.com",
                "password": "Password123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(response.data["has_patient"])

    def test_signup_without_patient(self):

        response = self.client.post(
            "/signup/",
            {
                "first_name": "Ghost",
                "last_name": "User",
                "dob": "2000-01-01",
                "phone": "5559999999",
                "email": "ghost@example.com",
                "password": "Password123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 404)


class ExplanationTests(TestCase):
    @patch("api.views_ai.genai.GenerativeModel")
    def test_explain_prescription_returns_message(self, mock_model):

        mock_response = MagicMock()
        mock_response.text = (
            "Your prescription is delayed due to an insurance issue."
        )

        mock_instance = MagicMock()
        mock_instance.generate_content.return_value = mock_response

        mock_model.return_value = mock_instance

        url = reverse("explain_prescription")
        response = self.client.post(
            url,
            {
                "drug_name": "Gabapentin",
                "status": "Delayed",
                "insurance_status": "REJECT 79",
                "patient_message": "Why can't I refill?"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            "message",
            response.data
        )


        self.assertEqual(
            response.data["message"],
            "Your prescription is delayed due to an insurance issue."
        )