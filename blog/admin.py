from django.contrib import admin
from .models import Category, Tag, Post, AffiliateProduct, Comment, AuthorProfile


class AffiliateProductInline(admin.TabularInline):
    model = AffiliateProduct
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'author', 'status', 'is_featured', 'views', 'published_at']
    list_filter = ['status', 'category', 'difficulty', 'is_featured']
    search_fields = ['title', 'content', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    inlines = [AffiliateProductInline]
    fieldsets = (
        ('Content', {'fields': ('title', 'slug', 'author', 'category', 'tags',
                                 'featured_image', 'excerpt', 'content', 'video_embed_url')}),
        ('Project details', {'fields': ('difficulty', 'estimated_cost', 'estimated_time',
                                         'materials', 'tools_needed', 'safety_tips')}),
        ('SEO & publishing', {'fields': ('meta_description', 'status', 'is_featured',
                                          'reading_time_minutes', 'published_at')}),
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'user', 'created_at', 'is_approved']
    list_filter = ['is_approved']


@admin.register(AuthorProfile)
class AuthorProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'website']
