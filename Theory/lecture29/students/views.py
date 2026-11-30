import logging
from django.http import JsonResponse
from .models import Student
from .utils import get_external_data

logger = logging.getLogger(__name__)

def health_check(request):
    return JsonResponse({"status": "ok"}, status=200)


def student_list(request):
    students = list(Student.objects.values("id", "name", "email"))
    return JsonResponse({"students": students}, status=200)



def student_detail(request, student_id):
    logger.info("Looking up student_id=%s", student_id)
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return JsonResponse({"error": "Student not found"}, status=404)
    return JsonResponse({"id": student.id, "name": student.name, "email": student.email}, status=200)



def external_data_view(request, item_id):
    result = get_external_data(item_id)
    if result["error"]:
        return JsonResponse(result, status=503)
    return JsonResponse(result, status=200)
