from django.conf import settings
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.core.validators import RegexValidator
from django.db import models


class UserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError("نام کاربری الزامی است")
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(username, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(
        "نام کاربری",
        max_length=150,
        unique=True,
        validators=[UnicodeUsernameValidator()],
    )
    is_active = models.BooleanField("فعال", default=True)
    is_staff = models.BooleanField("دسترسی به پنل ادمین", default=False)

    objects = UserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username
        
    @property
    def display_name(self):
        profile = getattr(self, "profile", None)
        if profile and (profile.first_name or profile.last_name):
            return f"{profile.first_name} {profile.last_name}".strip()
        return self.username

class Profile(models.Model):
    class Role(models.TextChoices):
        STUDENT = "student", "دانشجو"
        EXPERT = "expert", "متخصص"
        ENTHUSIAST = "enthusiast", "علاقه‌مند"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    first_name = models.CharField("نام", max_length=50, blank=True)
    last_name = models.CharField("نام خانوادگی", max_length=50, blank=True)
    email = models.EmailField("ایمیل", unique=True, null=True, blank=True)
    phone = models.CharField(
        "تلفن",
        max_length=15,
        blank=True,
        validators=[RegexValidator(r"^\+?\d{10,14}$", "شماره تلفن معتبر نیست.")],
    )
    role = models.CharField(
        "سطح", max_length=20, choices=Role.choices, default=Role.ENTHUSIAST
    )
    avatar = models.ImageField("عکس", upload_to="avatars/", blank=True)
    bio = models.TextField("درباره من", blank=True)
    skills = models.CharField("تخصص‌ها", max_length=255, blank=True)
    github = models.URLField("گیت‌هاب", blank=True)
    linkedin = models.URLField("لینکدین", blank=True)
    created_at = models.DateTimeField("تاریخ عضویت", auto_now_add=True)

    def __str__(self):
        return f"پروفایل {self.user.username}"