from django.contrib import admin

from .models import Article

from .models import Article, ArticleLike, Bookmark


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "status", "created_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("title", "summary", "body")
    filter_horizontal = ("tags",)
    readonly_fields = ("slug", "created_at", "updated_at")
    actions = ["make_published"]

    def get_changeform_initial_data(self, request):
        return {"author": request.user.pk}

    @admin.action(description="انتشار مقاله‌های انتخاب‌شده")
    def make_published(self, request, queryset):
        queryset.update(status=Article.Status.PUBLISHED)

@admin.register(ArticleLike)
class ArticleLikeAdmin(admin.ModelAdmin):
    list_display = ("user", "article", "created_at")


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ("user", "article", "created_at")