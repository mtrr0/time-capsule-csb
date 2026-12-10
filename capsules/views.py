from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Capsule
from .forms import CapsuleForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
# FIX 3: Initialize Fernet encryption
import os
from cryptography.fernet import Fernet
# fernet = Fernet(os.environ["CAPSULE_KEY"])

# Create your views here.

@login_required
def capsule_list(request):
    capsules = Capsule.objects.filter(owner=request.user)

    q = request.GET.get('q')

    if q:
        #FLAW 2: Injection; user input is directly inserted into the SQL query.
        query = f"SELECT * FROM capsules_capsule WHERE owner_id = {request.user.id} AND title LIKE '%{q}%'"
        capsules = Capsule.objects.raw(query)

        # FIX 2: Use Django ORM to safely handle user input.
        # capsules = capsules.filter(title__icontains=q)

    return render(request, 'capsules/list.html', {'capsules': capsules})

@login_required
def capsule_create(request):
    if request.method == 'POST':
        form = CapsuleForm(request.POST)

        if form.is_valid():
            capsule = form.save(commit=False)
            capsule.owner = request.user

            # FLAW 3: Cryptographic Failures (A02)
            # The message is stored in plain text.

            # FIX 3: Encrypt the message before saving.
            # capsule.message = fernet.encrypt(capsule.message.encode()).decode()
            
            capsule.save()
            return redirect('list')
    else:
        form = CapsuleForm()

    return render(request, 'capsules/create.html', {'form': form})

@login_required
def capsule_detail(request, capsule_id):
    # FLAW 1: Broken Access Control; no ownership or unlock date verification.
    capsule = get_object_or_404(Capsule, id=capsule_id)

    # FIX 1: Check ownership and unlock date.
    # capsule = get_object_or_404(
    #     Capsule, id=capsule_id, owner=request.user)
    # if not capsule.is_unlocked():
    #     return HttpResponseForbidden("This capsule is still locked.")

    # FIX 3: Decrypt the message before displaying it.
    # capsule.message = fernet.decrypt(capsule.message.encode()).decode()

    return render(request, 'capsules/detail.html', {'capsule': capsule})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('list')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


# FLAW 5: Security Logging and Monitoring Failures; failed login attempts are not explicitly logged.

# FIX 5: Record failed login attempts.
# import logging
# from django.contrib.auth.signals import user_login_failed
# from django.dispatch import receiver

# logger = logging.getLogger('security')

# @receiver(user_login_failed)
# def log_failed_login(sender, credentials, request, **kwargs):
#     username = credentials.get('username')
#     ip = request.META.get('REMOTE_ADDR') if request else 'unknown'
#     logger.warning("Failed login attempt for '%s' from %s", username, ip)