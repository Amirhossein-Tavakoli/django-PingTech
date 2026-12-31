from django.core.paginator import Paginator
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, render

from core.models import Category

from .models import Article


def article_list(request):
    articles = Article.objects.filter(
        status=Article.Status.PUBLISHED
    ).select_related("author__profile", "category")

    category_slug = request.GET.get("category", "")
    q = request.GET.get("q", "").strip()

    if category_slug:
        articles = articles.filter(category__slug=category_slug)
    if q:
        articles = articles.filter(
            Q(title__icontains=q) | Q(summary__icontains=q) | Q(body__icontains=q)
        )

    paginator = Paginator(articles, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    params = request.GET.copy()
    params.pop("page", None)

    context = {
        "page_obj": page_obj,
        "categories": Category.objects.all(),
        "current_category": category_slug,
        "q": q,
        "querystring": params.urlencode(),
    }
    return render(request, "articles/list.html", context)


def article_detail(request, slug):
    article = get_object_or_404(
        Article.objects.select_related("author__profile", "category").prefetch_related("tags"),
        slug=slug,
    )

    is_owner = request.user.is_authenticated and request.user == article.author
    if article.status != Article.Status.PUBLISHED and not (is_owner or request.user.is_staff):
        raise Http404

    related = (
        Article.objects.filter(status=Article.Status.PUBLISHED, category=article.category)
        .exclude(pk=article.pk)
        .select_related("author__profile", "category")[:3]
    )
    return render(request, "articles/detail.html", {"article": article, "related": related})