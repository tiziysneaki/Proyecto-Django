from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import EditUserForm

def index(request):
    return render(request, "Main/index.html")

def perfil(request):
    return render(request, "Main/perfil.html")

@login_required
def editar_perfil(request):
    if request.method == "POST":
        form = EditUserForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("Main:perfil")
    else:    
        form = EditUserForm(instance = request.user)
    return render(request, "Main/editar_perfil.html", {"form": form})