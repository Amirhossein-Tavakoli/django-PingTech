from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Profile, User


# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("اطلاعات بیشتر", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("اطلاعات بیشتر", {"fields": ("email", "role")}),
    )
    list_display = ("username", "email", "role", "is_staff")


admin.site.register(Profile)