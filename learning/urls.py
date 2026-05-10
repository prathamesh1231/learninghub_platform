from django.urls import path
from . import views

urlpatterns = [
    path('course/<slug:slug>/', views.learn, name='course_learn'),
    path('complete/<int:lecture_id>/', views.mark_complete, name='mark_complete'),
    path('certificate/<int:enrollment_id>/', views.certificate, name='certificate'),
]
