from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Capsule
from .forms import CapsuleForm

# Create your views here.

@login_required
def capsule_list(request):
    capsules = Capsule.objects.filter(owner=request.user)
    return render(request, 'capsules/list.html', {'capsules': capsules})


@login_required
def capsule_create(request):
    if request.method == 'POST':
        form = CapsuleForm(request.POST)

        if form.is_valid():
            capsule = form.save(commit=False)
            capsule.owner = request.user
            capsule.save()
            return redirect('list')
    else:
        form = CapsuleForm()

    return render(request, 'capsules/create.html', {'form': form})

@login_required
def capsule_detail(request, capsule_id):
    capsule = get_object_or_404(
        Capsule, id=capsule_id, owner=request.user
    )

    if not capsule.is_unlocked():
        return HttpResponseForbidden("This capsule is still locked.")

    return render(request, 'capsules/detail.html', {'capsule': capsule})