from django.urls import path
from students import views
urlpatterns = [
    path("api/health/", views.health_check, name="health-check"),
    path("api/students/", views.student_list, name="student-list"),
    path("api/students/<int:student_id>/", views.student_detail, name="student-detail"),
    path("api/external/<int:item_id>/", views.external_data_view, name="external-data"),
]
