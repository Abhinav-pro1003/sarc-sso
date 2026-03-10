import requests
from django.conf import settings


class AuthServiceError(Exception):
    pass


def _extract_error_message(response):
    try:
        payload = response.json()
    except ValueError:
        return None

    if isinstance(payload, dict):
        if isinstance(payload.get("error"), dict):
            message = payload["error"].get("message")
            if message:
                return str(message)
        if payload.get("detail"):
            return str(payload["detail"])
    return None


def register_with_auth(payload):
    url = f"{settings.AUTH_SERVICE_BASE_URL}/api/auth/register/"
    try:
        response = requests.post(url, json=payload, timeout=settings.AUTH_SERVICE_TIMEOUT)
    except requests.RequestException as exc:
        raise AuthServiceError("auth service unavailable") from exc

    if response.status_code >= 400:
        message = _extract_error_message(response) or "registration rejected by auth service"
        raise AuthServiceError(message)
    return response.json()


def verify_token(token):
    url = f"{settings.AUTH_SERVICE_BASE_URL}/api/auth/verify-token/"
    try:
        response = requests.post(url, json={"token": token}, timeout=settings.AUTH_SERVICE_TIMEOUT)
    except requests.RequestException as exc:
        raise AuthServiceError("auth service unavailable") from exc

    if response.status_code >= 400:
        raise AuthServiceError("token rejected by auth service")

    try:
        return response.json()
    except ValueError as exc:
        raise AuthServiceError("invalid auth service response") from exc
