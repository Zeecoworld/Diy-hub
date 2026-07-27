from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q, F
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator

from .models import Post, Category, Tag, Comment, Bookmark, Like
from .forms import CommentForm

PUBLISHED = {'status': 'published'}


def home(request):
    featured = Post.objects.filter(**PUBLISHED, is_featured=True).select_related('category').first()
    latest = Post.objects.filter(**PUBLISHED).exclude(pk=featured.pk if featured else None) \
        .select_related('category', 'author')[:9]
    popular = Post.objects.filter(**PUBLISHED).order_by('-views')[:5]
    categories = Category.objects.filter(is_active=True)[:6]
    return render(request, 'blog/home.html', {
        'featured': featured,
        'latest_posts': latest,
        'popular_posts': popular,
        'categories': categories,
    })


class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return Post.objects.filter(**PUBLISHED).select_related('category', 'author') \
            .prefetch_related('tags', 'affiliate_products')

    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        Post.objects.filter(pk=self.object.pk).update(views=F('views') + 1)
        return response

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        post = self.object
        ctx['comments'] = post.comments.filter(is_approved=True).select_related('user')
        ctx['comment_form'] = CommentForm()
        ctx['related_posts'] = Post.objects.filter(**PUBLISHED, category=post.category) \
            .exclude(pk=post.pk)[:4]
        if self.request.user.is_authenticated:
            ctx['is_liked'] = Like.objects.filter(user=self.request.user, post=post).exists()
            ctx['is_bookmarked'] = Bookmark.objects.filter(user=self.request.user, post=post).exists()
        ctx['likes_count'] = post.likes.count()
        return ctx


@login_required
def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
    return redirect(post.get_absolute_url())


@login_required
def toggle_like(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    return JsonResponse({'liked': created, 'count': post.likes.count()})


@login_required
def toggle_bookmark(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    bookmark, created = Bookmark.objects.get_or_create(user=request.user, post=post)
    if not created:
        bookmark.delete()
    return JsonResponse({'bookmarked': created})


@login_required
def my_bookmarks(request):
    posts = Post.objects.filter(bookmarked_by__user=request.user)
    return render(request, 'blog/bookmarks.html', {'posts': posts})


class CategoryDetailView(ListView):
    template_name = 'blog/category_detail.html'
    context_object_name = 'posts'
    paginate_by = 9

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'], is_active=True)
        return Post.objects.filter(**PUBLISHED, category=self.category)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['category'] = self.category
        return ctx


class TagDetailView(ListView):
    template_name = 'blog/tag_detail.html'
    context_object_name = 'posts'
    paginate_by = 9

    def get_queryset(self):
        self.tag = get_object_or_404(Tag, slug=self.kwargs['slug'])
        return Post.objects.filter(**PUBLISHED, tags=self.tag)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['tag'] = self.tag
        return ctx


def search(request):
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '')
    difficulty = request.GET.get('difficulty', '')

    results = Post.objects.filter(**PUBLISHED)
    if query:
        results = results.filter(
            Q(title__icontains=query) | Q(excerpt__icontains=query) | Q(content__icontains=query)
        )
    if category_slug:
        results = results.filter(category__slug=category_slug)
    if difficulty:
        results = results.filter(difficulty=difficulty)

    paginator = Paginator(results.distinct(), 9)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'blog/search.html', {
        'query': query,
        'page_obj': page_obj,
        'categories': Category.objects.filter(is_active=True),
        'difficulty': difficulty,
        'category_slug': category_slug,
    })


def author_detail(request, username):
    author = get_object_or_404(User, username=username)
    posts = Post.objects.filter(**PUBLISHED, author=author)
    return render(request, 'blog/author_detail.html', {'author': author, 'posts': posts})
