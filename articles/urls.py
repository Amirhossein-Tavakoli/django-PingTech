from django.urls import path

from . import views

app_name = "articles"

urlpatterns = [
    path("", views.article_list, name="list"),
    path("new/", views.article_create, name="create"),
    path("<str:slug>/edit/", views.article_edit, name="edit"),
    path("<str:slug>/delete/", views.article_delete, name="delete"),
    path("<str:slug>/", views.article_detail, name="detail"),
]