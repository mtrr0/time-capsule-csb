from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Capsule

# Create your views here.

@login_required
def capsule_list(request):
    capsules = Capsule.objects.filter(owner=request.user)
    return render(request, 'capsules/list.html', {'capsules': capsules})
