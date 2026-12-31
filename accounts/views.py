from django.contrib import messages
from django.contrib.auth import login
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProfileForm, RegisterForm
from .models import Profile, User
from django.contrib.auth.decorators import login_required


def register(request):
    if request.user.is_authenticated:
        return redirect("core:home")

    if request.method == "POST":
        user_form = RegisterForm(request.POST)
        profile_form = ProfileForm(request.POST, request.FILES)

        user_ok = user_form.is_valid()
        profile_ok = profile_form.is_valid()

        if user_ok and profile_ok:
            with transaction.atomic():
                user = user_form.save()
                profile = profile_form.save(commit=False)
                profile.user = user
                profile.save()
            login(request, user)
            messages.success(request, "حساب شما ساخته شد. خوش آمدی!")
            return redirect("accounts:profile", username=user.username)
    else:
        user_form = RegisterForm()
        profile_form = ProfileForm()

    return render(
        request,
        "accounts/register.html",
        {"user_form": user_form, "profile_form": profile_form},
    )


def profile_detail(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(user=profile_user)

    articles = profile_user.articles.select_related("category")
    if request.user != profile_user:
        articles = articles.filter(status="published")

    return render(
        request,
        "accounts/profile.html",
        {"profile_user": profile_user, "profile": profile, "articles": articles},
    )

@login_required
def profile_edit(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "پروفایل ذخیره شد.")
            return redirect("accounts:profile", username=request.user.username)
    else:
        form = ProfileForm(instance=profile)

    return render(request, "accounts/profile_edit.html", {"form": form})