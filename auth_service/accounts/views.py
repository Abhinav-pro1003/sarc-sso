from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken
from .models import Member
from .serializers import LoginSerializer, RegisterSerializer, TokenRefreshSerializer, TokenVerifyRelaySerializer


class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class VerifyTokenView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = TokenVerifyRelaySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        token = serializer.validated_data["token"]

        try:
            decoded = AccessToken(token)
            roll_number = decoded.get("roll_number")
            username = decoded.get("username")
            if not roll_number or not username:
                raise ValidationError("Token missing identity claims")

            if not Member.objects.filter(roll_number=roll_number, username=username).exists():
                return Response({"valid": False, "detail": "User no longer exists"}, status=status.HTTP_401_UNAUTHORIZED)

            return Response(
                {
                    "valid": True,
                    "identity": {
                        "username": username,
                        "name": decoded.get("name"),
                        "roll_number": roll_number,
                    },
                },
                status=status.HTTP_200_OK,
            )
        except (InvalidToken, TokenError, ValidationError):
            return Response({"valid": False, "detail": "Invalid token"}, status=status.HTTP_401_UNAUTHORIZED)


class RefreshTokenView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            refresh = RefreshToken(serializer.validated_data["refresh"])
            access = refresh.access_token
        except TokenError:
            return Response({"detail": "Invalid refresh token"}, status=status.HTTP_401_UNAUTHORIZED)

        return Response({"access": str(access)}, status=status.HTTP_200_OK)
