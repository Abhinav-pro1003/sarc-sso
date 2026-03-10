from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def root_status(_request):
    return JsonResponse(
        {
            "service": "auth_service",
            "status": "ok",
            "endpoints": {
                "register": "/api/auth/register/",
                "login": "/api/auth/login/",
                "refresh": "/api/auth/refresh/",
                "verify_token": "/api/auth/verify-token/",
            },
        }
    )


urlpatterns = [
    path("", root_status, name="root-status"),
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
]
