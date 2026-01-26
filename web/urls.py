from web.views import index, generate_student_data
from django.urls import path, include

urlpatterns = [
    path("", index, name="index"),
    path("students/", generate_student_data, name="generate_Students")
]