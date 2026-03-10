from django.contrib.auth.hashers import check_password, make_password
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Member


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ("username", "name", "roll_number", "hostel_number", "password")
        extra_kwargs = {"password": {"write_only": True, "min_length": 8}}

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        return super().create(validated_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")

        try:
            member = Member.objects.get(username=username)
        except Member.DoesNotExist:
            raise serializers.ValidationError("Invalid credentials")

        if not check_password(password, member.password):
            raise serializers.ValidationError("Invalid credentials")

        refresh = RefreshToken()
        refresh["username"] = member.username
        refresh["name"] = member.name
        refresh["roll_number"] = member.roll_number
        access = refresh.access_token

        return {
            "access": str(access),
            "refresh": str(refresh),
            "user": {
                "username": member.username,
                "name": member.name,
                "roll_number": member.roll_number,
                "hostel_number": member.hostel_number,
            },
        }


class TokenVerifyRelaySerializer(serializers.Serializer):
    token = serializers.CharField()


class TokenRefreshSerializer(serializers.Serializer):
    refresh = serializers.CharField()
