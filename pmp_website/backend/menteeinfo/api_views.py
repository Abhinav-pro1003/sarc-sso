from django.core.exceptions import ObjectDoesNotExist
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response
from rest_framework.views import APIView
from .auth_client import AuthServiceError, register_with_auth
from .models import (
    MentorshipSession,
    PMPProfile,
    ResumeFeedback,
    ResumeSubmission,
    ResumeVersion,
    ReviewAssignment,
    SavedMentor,
    WishlistItem,
)
from .permissions import (
    CentralizedTokenPermission,
    ReviewerOrAdmin,
    StudentOrAdmin,
    StudentReviewerOrAdmin,
)
from .serializers import (
    FeedbackCreateSerializer,
    MentorshipSessionSerializer,
    PMPProfileSerializer,
    PMPRelayRegistrationSerializer,
    ResumeFeedbackSerializer,
    ResumeUploadSerializer,
    ResumeVersionSerializer,
    SavedMentorSerializer,
    WishlistItemSerializer,
)


class PMPRegisterRelayView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = PMPRelayRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        auth_payload = {
            "username": data["username"],
            "name": data["name"],
            "roll_number": data["roll_number"],
            "hostel_number": data["hostel_number"],
            "password": data["password"],
        }

        try:
            register_with_auth(auth_payload)
        except AuthServiceError as exc:
            return Response({"detail": f"Auth registration failed: {exc}"}, status=status.HTTP_400_BAD_REQUEST)

        profile, _ = PMPProfile.objects.get_or_create(
            roll_number=data["roll_number"],
            defaults={
                "username": data["username"],
                "name": data["name"],
                "hostel_number": data["hostel_number"],
                "department_name": data.get("department", ""),
                "graduation_year_expected": data.get("graduation_year"),
                "mentorship_goal": data.get("mentorship_goal", ""),
            },
        )

        return Response({"message": "Registration successful", "profile": PMPProfileSerializer(profile).data}, status=201)


class PMPMeView(APIView):
    permission_classes = [CentralizedTokenPermission]

    def get(self, request):
        identity = request.verified_identity
        roll_number = identity.get("roll_number")

        profile, _ = PMPProfile.objects.get_or_create(
            roll_number=roll_number,
            defaults={
                "username": identity.get("username", ""),
                "name": identity.get("name", ""),
                "hostel_number": "",
            },
        )
        return Response(PMPProfileSerializer(profile).data)


def get_or_create_profile_from_identity(identity):
    roll_number = identity.get("roll_number")
    profile, _ = PMPProfile.objects.get_or_create(
        roll_number=roll_number,
        defaults={
            "username": identity.get("username", ""),
            "name": identity.get("name", ""),
            "hostel_number": "",
        },
    )
    return profile


class MentorListCreateView(APIView):
    permission_classes = [CentralizedTokenPermission]

    def get_profile(self, request):
        return get_or_create_profile_from_identity(request.verified_identity)

    def get(self, request):
        profile = self.get_profile(request)
        items = SavedMentor.objects.filter(user=profile).order_by("-created_at")
        return Response(SavedMentorSerializer(items, many=True).data)

    def post(self, request):
        profile = self.get_profile(request)
        serializer = SavedMentorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=profile)
        return Response(serializer.data, status=201)


class SessionListCreateView(APIView):
    permission_classes = [CentralizedTokenPermission]

    def get_profile(self, request):
        return get_or_create_profile_from_identity(request.verified_identity)

    def get(self, request):
        profile = self.get_profile(request)
        items = MentorshipSession.objects.filter(user=profile).order_by("-created_at")
        return Response(MentorshipSessionSerializer(items, many=True).data)

    def post(self, request):
        profile = self.get_profile(request)
        serializer = MentorshipSessionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=profile)
        return Response(serializer.data, status=201)


class WishlistListCreateView(APIView):
    permission_classes = [CentralizedTokenPermission]

    def get_profile(self, request):
        return get_or_create_profile_from_identity(request.verified_identity)

    def get(self, request):
        profile = self.get_profile(request)
        items = WishlistItem.objects.filter(user=profile).order_by("-created_at")
        return Response(WishlistItemSerializer(items, many=True).data)

    def post(self, request):
        profile = self.get_profile(request)
        serializer = WishlistItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=profile)
        return Response(serializer.data, status=201)


class ResumeUploadView(APIView):
    permission_classes = [StudentOrAdmin]

    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        if request.actor_role == "student" and request.actor_roll_number != data["roll_number"]:
            raise PermissionDenied("Students can only upload their own resume")

        submission, _ = ResumeSubmission.objects.get_or_create(
            roll_number=data["roll_number"],
            defaults={"student_name": data["student_name"], "uploaded_by_role": request.actor_role},
        )
        latest = submission.versions.order_by("-version_number").first()
        version_number = 1 if latest is None else latest.version_number + 1
        version = ResumeVersion.objects.create(
            submission=submission,
            version_number=version_number,
            resume_url=data["resume_url"],
        )
        return Response({"submission_id": submission.id, "version": ResumeVersionSerializer(version).data}, status=201)


class ResumeVersionsView(APIView):
    permission_classes = [StudentReviewerOrAdmin]

    def get(self, request):
        roll_number = request.query_params.get("roll_number")
        if not roll_number:
            return Response({"detail": "roll_number is required"}, status=400)
        if request.actor_role == "student" and request.actor_roll_number != roll_number:
            raise PermissionDenied("Students can only view their own versions")

        try:
            submission = ResumeSubmission.objects.get(roll_number=roll_number)
        except ObjectDoesNotExist:
            return Response([], status=200)
        versions = submission.versions.order_by("-version_number")
        return Response(ResumeVersionSerializer(versions, many=True).data)


class AddFeedbackView(APIView):
    permission_classes = [ReviewerOrAdmin]

    def post(self, request):
        serializer = FeedbackCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        if request.actor_role == "reviewer" and request.actor_roll_number != data["reviewer_roll_number"]:
            raise PermissionDenied("Reviewers can only submit feedback as themselves")

        try:
            submission = ResumeSubmission.objects.get(id=data["submission_id"])
            version = ResumeVersion.objects.get(id=data["version_id"], submission=submission)
        except ObjectDoesNotExist:
            return Response({"detail": "Invalid submission/version"}, status=400)

        assignment, _ = ReviewAssignment.objects.get_or_create(
            submission=submission,
            reviewer_roll_number=data["reviewer_roll_number"],
            defaults={"reviewer_name": data["reviewer_name"]},
        )
        feedback = ResumeFeedback.objects.create(
            assignment=assignment,
            version=version,
            feedback_text=data["feedback_text"],
        )
        return Response(ResumeFeedbackSerializer(feedback).data, status=201)


class FeedbackHistoryView(APIView):
    permission_classes = [StudentReviewerOrAdmin]

    def get(self, request):
        roll_number = request.query_params.get("roll_number")
        if not roll_number:
            return Response({"detail": "roll_number is required"}, status=400)
        if request.actor_role == "student" and request.actor_roll_number != roll_number:
            raise PermissionDenied("Students can only view their own feedback history")

        feedback = ResumeFeedback.objects.filter(assignment__submission__roll_number=roll_number).order_by("-created_at")
        return Response(ResumeFeedbackSerializer(feedback, many=True).data)
