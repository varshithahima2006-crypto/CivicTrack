
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import logout
from django.views.decorators.http import require_POST

from .models import Complaint
from .forms import ComplaintForm


# HOME PAGE
@login_required
def home(request):

    user_complaints = Complaint.objects.filter(
        owner=request.user
    )

    total_complaints = user_complaints.count()

    pending_complaints = user_complaints.filter(
        status='Pending'
    ).count()

    in_progress_complaints = user_complaints.filter(
        status='In Progress'
    ).count()

    resolved_complaints = user_complaints.filter(
        status='Resolved'
    ).count()

    recent_complaints = user_complaints.order_by(
        '-created_at'
    )[:5]

    context = {
        'total_complaints': total_complaints,
        'pending_complaints': pending_complaints,
        'in_progress_complaints': in_progress_complaints,
        'resolved_complaints': resolved_complaints,
        'recent_complaints': recent_complaints,
    }

    return render(
        request,
        'complaints/home.html',
        context
    )


# SUBMIT COMPLAINT
@login_required
def submit_complaint(request):

    if request.method == 'POST':

        form = ComplaintForm(request.POST)

        if form.is_valid():

            complaint = form.save(commit=False)
            complaint.owner = request.user
            complaint.save()

            messages.success(
                request,
                'Your complaint has been submitted successfully!'
            )

            return redirect('home')

    else:
        form = ComplaintForm()

    return render(
        request,
        'complaints/submit_complaint.html',
        {'form': form}
    )


# MY COMPLAINTS
@login_required
def my_complaints(request):

    complaints = Complaint.objects.filter(
        owner=request.user
    ).order_by('-created_at')

    complaint_id = request.GET.get('complaint_id')

    if complaint_id:
        complaints = complaints.filter(id=complaint_id)

    context = {
        'complaints': complaints,
    }

    return render(
        request,
        'complaints/my_complaints.html',
        context
    )


# COMPLAINT DETAILS
@login_required
def complaint_details(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id,
        owner=request.user
    )

    return render(
        request,
        'complaints/complaint_details.html',
        {'complaint': complaint}
    )


# REOPEN COMPLAINT
@login_required
@require_POST
def reopen_complaint(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id,
        owner=request.user
    )

    if complaint.status != 'Resolved':

        messages.error(
            request,
            'Only resolved complaints can be reopened.'
        )

        return redirect(
            'complaint_details',
            complaint_id=complaint.id
        )

    if complaint.reopen_requested:

        messages.warning(
            request,
            'You have already requested to reopen this complaint.'
        )

        return redirect(
            'complaint_details',
            complaint_id=complaint.id
        )

    reason = request.POST.get(
        'reopen_reason', ''
    ).strip()

    if not reason:

        messages.error(
            request,
            'Please provide a reason for reopening.'
        )

        return redirect(
            'complaint_details',
            complaint_id=complaint.id
        )

    complaint.reopen_requested = True
    complaint.reopen_reason = reason

    complaint.save(
        update_fields=[
            'reopen_requested',
            'reopen_reason'
        ]
    )

    messages.success(
        request,
        'Your complaint reopening request has been submitted successfully!'
    )

    return redirect(
        'complaint_details',
        complaint_id=complaint.id
    )


# USER REGISTRATION
def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            user.email = request.POST.get(
                'email', ''
            ).strip()

            user.save(update_fields=['email'])

            messages.success(
                request,
                'Registration successful! Please login.'
            )

            return redirect('login')

    else:
        form = UserCreationForm()

    return render(
        request,
        'complaints/register.html',
        {'form': form}
    )


# USER LOGOUT
@require_POST
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out successfully!'
    )

    return redirect('login')
