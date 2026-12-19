from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
# Create your models here.



class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "student", "دانشجو"
        EXPERT = "expert", "متخصص"
        ENTHUSIAST = "enthusiast", "علاقه‌مند"

    email = models.EmailField("ایمیل", unique=True)
    role = models.CharField(
        "سطح", max_length=20, choices=Role.choices, default=Role.ENTHUSIAST
    )

    def __str__(self):
        return self.username


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    bio = models.TextField("درباره من", blank=True)
    avatar = models.ImageField("عکس", upload_to="avatars/", blank=True)
    skills = models.CharField("تخصص‌ها", max_length=255, blank=True)
    github = models.URLField("گیت‌هاب", blank=True)
    linkedin = models.URLField("لینکدین", blank=True)

    def __str__(self):
        return f"پروفایل {self.user.username}"