from django.shortcuts import render, get_object_or_404
from .models import Post

def post_list(request):
    request.breadcrumbs = [("Блог", None)]
    posts = Post.objects.filter(published=True)[:20]
    return render(request, "blog/list.html", {"posts": posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, published=True)
    request.breadcrumbs = [("Блог", "/blog/"), (post.title, None)]
    return render(request, "blog/detail.html", {"post": post})
