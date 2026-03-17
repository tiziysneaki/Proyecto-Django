from django.shortcuts import render, redirect
from .models import Post
from django.conf import settings
from .forms import PostForm
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy
print(settings.DATABASES)

def post_list(request):
    busqueda= request.GET.get("busqueda", None)
    if busqueda:
        post_list = Post.objects.filter(titulo__icontains=busqueda)
    else:
        post_list = Post.objects.all()
    return render(request,"blog/post_list.html", context= {"posts": post_list})

def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            if request.user.is_authenticated:
                post.author = request.user
                post.save()
                return redirect("blog:post_list")
            else:
                form.add_error(None,"User must be logged in to create a post.")
    else:
        form = PostForm()
    return render(request, "blog/post_create.html", context= {"form":form})

class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        queryset = super().get_queryset()
        busqueda = self.request.GET.get("busqueda", None)
        if busqueda:
            queryset = queryset.filter(titulo__icontains=busqueda)
        return queryset
    
class PostDetailView(DetailView):
    model = Post
class PostDeleteView(DeleteView):
    model = Post
    success_url = reverse_lazy("blog:post_list")