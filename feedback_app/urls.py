from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_feedback, name='submit_feedback'),
    path('all/', views.feedback_list, name='feedback_list'),
]
