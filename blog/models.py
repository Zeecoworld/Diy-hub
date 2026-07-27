from django.db import models
from django.conf import settings
from django.urls import reverse
from django.utils.text import slugify
from django.utils import timezone
from cloudinary.models import CloudinaryField


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=110, unique=True, blank=True)
    description = models.TextField(blank=True)
    image = CloudinaryField('image', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:category_detail', args=[self.slug])


class Tag(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=70, unique=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:tag_detail', args=[self.slug])


class AuthorProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    avatar = CloudinaryField('image', blank=True, null=True)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Post(models.Model):
    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                null=True, related_name='posts')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True,
                                  related_name='posts')
    tags = models.ManyToManyField(Tag, blank=True, related_name='posts')

    featured_image = CloudinaryField('image', blank=True, null=True)
    excerpt = models.CharField(max_length=300, blank=True)
    content = models.TextField()

    video_embed_url = models.URLField(blank=True, help_text='YouTube/Vimeo embed URL')

    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='beginner')
    estimated_cost = models.CharField(max_length=60, blank=True, help_text='e.g. "$20–$40"')
    estimated_time = models.CharField(max_length=60, blank=True, help_text='e.g. "2–3 hours"')
    materials = models.TextField(blank=True, help_text='One item per line')
    tools_needed = models.TextField(blank=True, help_text='One item per line')
    safety_tips = models.TextField(blank=True, help_text='One item per line')

    meta_description = models.CharField(max_length=300, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)
    reading_time_minutes = models.PositiveIntegerField(default=5)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-published_at', '-created_at']
        indexes = [models.Index(fields=['-published_at'])]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:240]
        if self.status == 'published' and not self.published_at:
            self.published_at = timezone.now()
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:post_detail', args=[self.slug])

    def materials_list(self):
        return [m.strip() for m in self.materials.splitlines() if m.strip()]

    def tools_list(self):
        return [t.strip() for t in self.tools_needed.splitlines() if t.strip()]

    def safety_tips_list(self):
        return [s.strip() for s in self.safety_tips.splitlines() if s.strip()]


class AffiliateProduct(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='affiliate_products')
    name = models.CharField(max_length=200)
    image = CloudinaryField('image', blank=True, null=True)
    price = models.CharField(max_length=40, blank=True)
    affiliate_url = models.URLField()
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)
    pros = models.TextField(blank=True, help_text='One per line')
    cons = models.TextField(blank=True, help_text='One per line')
    best_for = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name

    def pros_list(self):
        return [p.strip() for p in self.pros.splitlines() if p.strip()]

    def cons_list(self):
        return [c.strip() for c in self.cons.splitlines() if c.strip()]


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              related_name='comments')
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_approved = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Comment by {self.user} on {self.post}'


class Bookmark(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookmarks')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='bookmarked_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'post']


class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='likes')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'post']
