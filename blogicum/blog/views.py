from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from core.constants import POSTS_BY_PAGE
from .models import Category, Post


def get_filtered_posts(queryset):
    return queryset.select_related(
        'author', 'category', 'location'
    ).filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    post_list = get_filtered_posts(Post.objects)[:POSTS_BY_PAGE]
    return render(request, 'blog/index.html', {'post_list': post_list})


def post_detail(request, post_id):
    post = get_object_or_404(
        get_filtered_posts(Post.objects),
        pk=post_id
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category, 
        slug=category_slug, 
        is_published=True
    )
    post_list = get_filtered_posts(category.posts)
    return render(request, 'blog/category.html', {
        'post_list': post_list,
        'category': category
    })