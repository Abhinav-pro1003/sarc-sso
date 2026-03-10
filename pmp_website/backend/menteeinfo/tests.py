from django.test import TestCase
from rest_framework.test import APIClient
from unittest.mock import patch
from .models import PMPProfile, ResumeSubmission, ResumeVersion


class ResumePermissionTests(TestCase):
    def test_role_header_required(self):
        client = APIClient()
        response = client.get("/api/resume/versions/?roll_number=22B1234")
        self.assertEqual(response.status_code, 403)


class PMPAuthIntegrationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.identity = {"username": "demo", "name": "Demo User", "roll_number": "22B1234"}
        self.headers = {"HTTP_AUTHORIZATION": "Bearer good-token"}

    @patch("menteeinfo.permissions.verify_token")
    def test_first_access_creates_profile(self, mock_verify):
        mock_verify.return_value = {"valid": True, "identity": self.identity}

        response = self.client.get("/api/pmp/mentors/", **self.headers)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(PMPProfile.objects.filter(roll_number="22B1234").exists())

    @patch("menteeinfo.permissions.verify_token")
    def test_add_and_list_wishlist(self, mock_verify):
        mock_verify.return_value = {"valid": True, "identity": self.identity}

        create = self.client.post(
            "/api/pmp/wishlist/",
            {"company": "Acme", "role": "SWE", "priority": 1},
            format="json",
            **self.headers,
        )
        self.assertEqual(create.status_code, 201)

        listing = self.client.get("/api/pmp/wishlist/", **self.headers)
        self.assertEqual(listing.status_code, 200)
        self.assertEqual(len(listing.data), 1)
        self.assertEqual(listing.data[0]["company"], "Acme")


class ResumeFlowTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_student_can_upload_own_resume(self):
        response = self.client.post(
            "/api/resume/upload/",
            {
                "roll_number": "22B1234",
                "student_name": "Demo User",
                "resume_url": "https://example.com/resume-v1.pdf",
            },
            format="json",
            HTTP_X_USER_ROLE="student",
            HTTP_X_USER_ROLL_NUMBER="22B1234",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(ResumeSubmission.objects.count(), 1)
        self.assertEqual(ResumeVersion.objects.count(), 1)

    def test_student_cannot_upload_other_student_resume(self):
        response = self.client.post(
            "/api/resume/upload/",
            {
                "roll_number": "22B9999",
                "student_name": "Another User",
                "resume_url": "https://example.com/resume-v1.pdf",
            },
            format="json",
            HTTP_X_USER_ROLE="student",
            HTTP_X_USER_ROLL_NUMBER="22B1234",
        )
        self.assertEqual(response.status_code, 403)
