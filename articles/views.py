from django.core.paginator import Paginator
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, render

from core.models import Category

from .models import Article

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from core.models import Category

from .forms import ArticleForm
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


def can_write(user):
    # شرط نوشتن مقاله. اگر بخواهیم فقط «متخصص‌ها» بنویسند، فقط همین‌جا عوض می‌شود:
    # return user.is_staff or getattr(getattr(user, "profile", None), "role", None) == "expert"
    return user.is_authenticated


@login_required
def article_create(request):
    if not can_write(request.user):
        raise PermissionDenied

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            if request.user.is_staff:
                article.status = Article.Status.PUBLISHED
                note = "مقاله منتشر شد."
            else:
                article.status = Article.Status.DRAFT
                note = "مقاله ذخیره شد و پس از تأیید ادمین منتشر می‌شود."
            article.save()
            form.save_m2m()
            messages.success(request, note)
            return redirect(article)
    else:
        form = ArticleForm()

    return render(request, "articles/form.html", {"form": form, "title": "مقاله‌ی جدید"})


@login_required
def article_edit(request, slug):
    article = get_object_or_404(Article, slug=slug, author=request.user)

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, "تغییرات ذخیره شد.")
            return redirect(article)
    else:
        form = ArticleForm(instance=article)

    return render(request, "articles/form.html", {"form": form, "title": "ویرایش مقاله"})


@login_required
def article_delete(request, slug):
    article = get_object_or_404(Article, slug=slug, author=request.user)

    if request.method == "POST":
        article.delete()
        messages.success(request, "مقاله حذف شد.")
        return redirect("articles:list")

    return render(request, "articles/confirm_delete.html", {"article": article})