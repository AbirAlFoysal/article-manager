from django.contrib import admin

from apps.articles.models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'is_featured', 'updated_at')
    search_fields = ('title', 'slug', 'summary', 'body')
    list_filter = ('is_published', 'is_featured', 'created_at', 'updated_at')
    prepopulated_fields = {'slug': ('title',)}
