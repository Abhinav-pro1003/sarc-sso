from django.test import TestCase
from rest_framework.test import APIClient


class AuthApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_login_verify(self):
        payload = {
            "username": "demo_user",
            "name": "Demo User",
            "roll_number": "22B1234",
            "hostel_number": "H1",
            "password": "demoPass123",
        }
        reg = self.client.post("/api/auth/register/", payload, format="json")
        self.assertEqual(reg.status_code, 201)

        login = self.client.post(
            "/api/auth/login/",
            {"username": payload["username"], "password": payload["password"]},
            format="json",
        )
        self.assertEqual(login.status_code, 200)
        token = login.data["access"]
        refresh = login.data["refresh"]

        verify = self.client.post("/api/auth/verify-token/", {"token": token}, format="json")
        self.assertEqual(verify.status_code, 200)
        self.assertTrue(verify.data["valid"])

        refresh_res = self.client.post("/api/auth/refresh/", {"refresh": refresh}, format="json")
        self.assertEqual(refresh_res.status_code, 200)
        self.assertIn("access", refresh_res.data)
