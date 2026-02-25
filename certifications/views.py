from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from .models import Certificate
from .forms import CertificateForm


# ---------------- HOME ----------------
def home(request):
    return render(request, 'home.html')


# ---------------- REGISTER ----------------
def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = UserCreationForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")

    return render(request, 'register.html', {'form': form})


# ---------------- LOGIN ----------------
def user_login(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('dashboard')

    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.is_staff:
                messages.success(request, "Admin login successful!")
                return redirect('admin_dashboard')
            else:
                messages.success(request, "Login successful!")
                return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('home')


# ---------------- USER DASHBOARD ----------------
@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')

    certificates = Certificate.objects.filter(user=request.user)

    total = certificates.count()
    verified = certificates.filter(is_verified=True).count()
    pending = certificates.filter(is_verified=False).count()
    expiring_soon = sum(1 for cert in certificates if cert.is_expiring_soon())

    return render(request, 'dashboard.html', {
        'certificates': certificates,
        'total': total,
        'verified': verified,
        'pending': pending,
        'expiring_soon': expiring_soon,
    })


# ---------------- ADMIN DASHBOARD ----------------
@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('dashboard')

    certificates = Certificate.objects.all()

    total = certificates.count()
    verified = certificates.filter(is_verified=True).count()
    pending = certificates.filter(is_verified=False).count()

    return render(request, 'admin_dashboard.html', {
        'certificates': certificates,
        'total': total,
        'verified': verified,
        'pending': pending,
    })


# ---------------- VERIFY CERTIFICATE ----------------
@login_required
def verify_certificate(request, pk):
    if not request.user.is_staff:
        return redirect('dashboard')

    certificate = get_object_or_404(Certificate, pk=pk)
    certificate.is_verified = True
    certificate.save()
    messages.success(request, "Certificate verified successfully!")
    return redirect('admin_dashboard')


# ---------------- USER FEATURES ----------------
@login_required
def upload_certificate(request):
    form = CertificateForm(request.POST or None, request.FILES or None)

    if request.method == 'POST' and form.is_valid():
        cert = form.save(commit=False)
        cert.user = request.user
        cert.save()
        messages.success(request, "Certificate uploaded successfully!")
        return redirect('dashboard')

    return render(request, 'upload.html', {'form': form})


@login_required
def edit_certificate(request, pk):
    certificate = get_object_or_404(Certificate, pk=pk, user=request.user)

    form = CertificateForm(request.POST or None, request.FILES or None, instance=certificate)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Certificate updated successfully!")
        return redirect('dashboard')

    return render(request, 'upload.html', {'form': form})


@login_required
def delete_certificate(request, pk):
    certificate = get_object_or_404(Certificate, pk=pk)

    if not request.user.is_staff and certificate.user != request.user:
        return redirect('dashboard')

    certificate.delete()
    messages.success(request, "Certificate deleted successfully!")
    return redirect('dashboard')