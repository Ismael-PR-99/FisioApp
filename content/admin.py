from django.contrib import admin
from .models import Article, Category, Tag, Resource


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "created_at"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "description"]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name"]


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "author", "is_published", "is_verified", "published_at", "views_count"]
    list_filter = ["is_published", "is_verified", "category", "created_at"]
    search_fields = ["title", "content", "excerpt"]
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ["tags"]
    date_hierarchy = "published_at"
    
    fieldsets = (
        ("Contenido", {
            "fields": ("title", "slug", "excerpt", "content", "image_url")
        }),
        ("Clasificación", {
            "fields": ("category", "tags")
        }),
        ("Autoría y Verificación", {
            "fields": ("author", "is_verified", "reviewed_by", "source_url")
        }),
        ("Publicación", {
            "fields": ("is_published", "published_at")
        }),
        ("Estadísticas", {
            "fields": ("views_count",),
            "classes": ("collapse",)
        }),
    )


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ["title", "resource_type", "category", "is_public", "downloads_count", "created_at"]
    list_filter = ["resource_type", "is_public", "category"]
    search_fields = ["title", "description"]
    filter_horizontal = ["tags"]
