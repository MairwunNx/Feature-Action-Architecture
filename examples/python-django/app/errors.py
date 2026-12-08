from django.http import JsonResponse

from shared.lib.errors import InvalidInput, NotFound


class ErrorMiddleware:
    """Maps the two shared errors to HTTP codes in one place."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        if isinstance(exception, InvalidInput):
            return JsonResponse({"error": str(exception)}, status=400)
        if isinstance(exception, NotFound):
            return JsonResponse({"error": str(exception)}, status=404)
        return None
