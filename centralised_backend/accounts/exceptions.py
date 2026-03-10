from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return response

    detail = response.data
    message = "Request failed"
    if isinstance(detail, dict):
        if "detail" in detail:
            message = detail.get("detail", message)
        else:
            for key, value in detail.items():
                if isinstance(value, list) and value:
                    message = f"{key}: {value[0]}"
                    break
                if isinstance(value, str):
                    message = f"{key}: {value}"
                    break
    elif isinstance(detail, list) and detail:
        message = str(detail[0])
    elif isinstance(detail, str):
        message = detail

    response.data = {
        "error": {
            "code": response.status_code,
            "message": str(message),
            "details": detail,
        }
    }
    return response
