
from django.urls import path
from . import views

urlpatterns = [

    # HOME PAGE
    path('', views.home, name='home'),

    # USER REGISTRATION
    path('register/', views.register, name='register'),

    # SUBMIT COMPLAINT
    path(
        'submit-complaint/',
        views.submit_complaint,
        name='submit_complaint'
    ),

    # MY COMPLAINTS
    path(
        'my-complaints/',
        views.my_complaints,
        name='my_complaints'
    ),

    # COMPLAINT DETAILS
    path(
        'complaint/<int:complaint_id>/',
        views.complaint_details,
        name='complaint_details'
    ),

    # REOPEN COMPLAINT
    path(
        'complaint/<int:complaint_id>/reopen/',
        views.reopen_complaint,
        name='reopen_complaint'
    ),

    # USER LOGOUT
    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

]
