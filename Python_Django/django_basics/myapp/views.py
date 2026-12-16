from django.http import HttpResponse
from django.views.decorators.http import require_GET

@require_GET
def home(request):
    return HttpResponse("Welcome to My Django Project!")

@require_GET
def student_detail(request, student_id):
    return HttpResponse(f"Student ID: {student_id}")