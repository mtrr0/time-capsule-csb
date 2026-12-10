from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Capsule
from .forms import CapsuleForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

import os
from cryptography.fernet import Fernet

# fix 3: load the encryption key from the environment
# fernet = Fernet(os.environ["CAPSULE_KEY"])

# Create your views here.

@login_required
def capsule_list(request):
    capsules = Capsule.objects.filter(owner=request.user)

    search_title = request.GET.get('q')

    if search_title:
        # flaw 2 The title entered in the search bar becomes part of the SQL query instead of being treated as data.
        query = f"SELECT * FROM capsules_capsule WHERE owner_id = {request.user.id} AND title LIKE '%{search_title}%'"
        capsules = Capsule.objects.raw(query)

        # fix 2: using the ORM which escapes the input so that the query doesnt change
        # capsules = capsules.filter(title__icontains=search_title)

    return render(request, 'capsules/list.html', {'capsules': capsules})

@login_required
def capsule_create(request):
    if request.method == 'POST':
        form = CapsuleForm(request.POST)

        if form.is_valid():
            new_capsule = form.save(commit=False)
            new_capsule.owner = request.user

            # flaw 3: even when a capsule is locked (later date) its private message can be read directly from the database.

            # fix 3 Encrypt the message before saving the capsule.
            # new_capsule.message = fernet.encrypt(new_capsule.message.encode()).decode()
            
            new_capsule.save()
            return redirect('list')
    else:
        form = CapsuleForm()

    return render(request, 'capsules/create.html', {'form': form})

@login_required
def capsule_detail(request, capsule_id):
    # flaw 1 Broken Access Control: knowing the ID of the capsule is enough to open it.
    capsule = get_object_or_404(Capsule, id=capsule_id)

    # fix 1 making sure that the capsule belongs to the logged in user.
    # capsule = get_object_or_404(Capsule, id=capsule_id, owner=request.user)
    # even if the logged in user is the owner, the user should wait until the openning date
    # if not capsule.is_unlocked():
    #     return HttpResponseForbidden("This capsule is still locked.")

    # fix 3 the message is decrypted only after access checks
    # capsule.message = fernet.decrypt(capsule.message.encode()).decode()

    return render(request, 'capsules/detail.html', {'capsule': capsule})


def register(request):
    if request.method == 'POST':
        registration_form = UserCreationForm(request.POST)

        if registration_form.is_valid():
            user = registration_form.save()
            login(request, user)
            return redirect('list')
    else:
        registration_form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': registration_form})


# flaw 5 there is no dedicated security log (for investigation purposes) if someone tries to log into another user's account

# fix 5 is to keep track of failed logins, including the following information: the attempted username and the IP address, without recording the password.

# import logging
# from django.contrib.auth.signals import user_login_failed
# from django.dispatch import receiver

# logger = logging.getLogger('security')

# @receiver(user_login_failed)
# def log_failed_login(sender, credentials, request, **kwargs):
#     username = credentials.get('username')
#     ip = request.META.get('REMOTE_ADDR') if request else 'unknown'
#     logger.warning("Failed login attempt for '%s' from %s", username, ip)