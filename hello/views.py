from django.http import HttpResponse


def hello_world(request):
    """Simple Hello World view."""
    return HttpResponse("Hello, World! This is a Django app deployed on Render.com with CI/CD!")

