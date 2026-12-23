
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # User Login
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(
            template_name='complaints/login.html'
        ),
        name='login'
    ),

    # Complaints Application
    path('', include('complaints.urls')),
]
