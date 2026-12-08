from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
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