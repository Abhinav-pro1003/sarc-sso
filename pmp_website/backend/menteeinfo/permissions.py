from rest_framework.exceptions import AuthenticationFailed, PermissionDenied
from rest_framework.permissions import BasePermission
from .auth_client import AuthServiceError, verify_token


class CentralizedTokenPermission(BasePermission):
    def has_permission(self, request, view):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            raise AuthenticationFailed("Missing bearer token")

        token = header.split(" ", 1)[1].strip()
        if not token:
            raise AuthenticationFailed("Empty token")

        try:
            data = verify_token(token)
        except AuthServiceError:
            raise AuthenticationFailed("Token verification failed")

        if not data.get("valid"):
            raise AuthenticationFailed("Invalid token")

        identity = data.get("identity", {})
        if not identity.get("roll_number") or not identity.get("username"):
            raise AuthenticationFailed("Invalid identity claims")

        request.verified_identity = identity
        return True


class RoleHeaderPermission(BasePermission):
    allowed_roles = ()

    def has_permission(self, request, view):
        role = request.headers.get("X-User-Role", "").strip().lower()
        roll_number = request.headers.get("X-User-Roll-Number", "").strip()
        if not role:
            raise AuthenticationFailed("Missing X-User-Role header")
        if not roll_number:
            raise AuthenticationFailed("Missing X-User-Roll-Number header")
        if role not in self.allowed_roles:
            raise PermissionDenied("Role is not allowed for this action")

        request.actor_role = role
        request.actor_roll_number = roll_number
        return True


class StudentOrAdmin(RoleHeaderPermission):
    allowed_roles = ("student", "admin")


class ReviewerOrAdmin(RoleHeaderPermission):
    allowed_roles = ("reviewer", "admin")


class StudentReviewerOrAdmin(RoleHeaderPermission):
    allowed_roles = ("student", "reviewer", "admin")
