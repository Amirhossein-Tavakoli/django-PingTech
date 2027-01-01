from django.urls import path

from . import views

app_name = "articles"

urlpatterns = [
    path("", views.article_list, name="list"),
    path("new/", views.article_create, name="create"),
    path("saved/", views.bookmark_list, name="saved"),
    path("<str:slug>/like/", views.article_like, name="like"),
    path("<str:slug>/bookmark/", views.article_bookmark, name="bookmark"),
    path("<str:slug>/edit/", views.article_edit, name="edit"),
    path("<str:slug>/delete/", views.article_delete, name="delete"),
    path("<str:slug>/", views.article_detail, name="detail"),
]