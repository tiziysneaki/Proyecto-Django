from django.shortcuts import render

# Create your views here.
def index(request):
    context = {"mensaje": "[|] ~ [|]"}
    return render(request, "miapp/index.html", context)