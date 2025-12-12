from django.contrib import admin
from django.urls import path, include
from feedback_app import views as feedback_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password
    path('', feedback_views.home, name='home'),
    path('register/', feedback_views.register, name='register'),
    path('feedback/', include('feedback_app.urls')),
]
