from rest_framework import serializers
from .models import (
    MentorshipSession,
    PMPProfile,
    ResumeFeedback,
    ResumeVersion,
    SavedMentor,
    WishlistItem,
)


class PMPRelayRegistrationSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=50)
    name = serializers.CharField(max_length=100)
    roll_number = serializers.CharField(max_length=20)
    hostel_number = serializers.CharField(max_length=10)
    password = serializers.CharField(write_only=True, min_length=8)
    department = serializers.CharField(max_length=80, required=False, allow_blank=True)
    graduation_year = serializers.IntegerField(required=False)
    mentorship_goal = serializers.CharField(required=False, allow_blank=True)


class PMPProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PMPProfile
        fields = "__all__"


class SavedMentorSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavedMentor
        fields = ("id", "mentor_name", "mentor_domain", "notes", "created_at")
        read_only_fields = ("id", "created_at")


class MentorshipSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MentorshipSession
        fields = ("id", "mentor_name", "session_topic", "session_date", "status", "created_at")
        read_only_fields = ("id", "created_at")


class WishlistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = WishlistItem
        fields = ("id", "company", "role", "priority", "created_at")
        read_only_fields = ("id", "created_at")


class ResumeUploadSerializer(serializers.Serializer):
    roll_number = serializers.CharField(max_length=20)
    student_name = serializers.CharField(max_length=100)
    resume_url = serializers.URLField()


class ResumeVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeVersion
        fields = ("id", "version_number", "resume_url", "uploaded_at")


class FeedbackCreateSerializer(serializers.Serializer):
    submission_id = serializers.IntegerField()
    version_id = serializers.IntegerField()
    reviewer_roll_number = serializers.CharField(max_length=20)
    reviewer_name = serializers.CharField(max_length=100)
    feedback_text = serializers.CharField()


class ResumeFeedbackSerializer(serializers.ModelSerializer):
    reviewer_roll_number = serializers.CharField(source="assignment.reviewer_roll_number", read_only=True)
    reviewer_name = serializers.CharField(source="assignment.reviewer_name", read_only=True)
    version_number = serializers.IntegerField(source="version.version_number", read_only=True)

    class Meta:
        model = ResumeFeedback
        fields = ("id", "reviewer_roll_number", "reviewer_name", "version_number", "feedback_text", "created_at")
