from django.db import models


class ContactMessage(models.Model):
    name = models.CharField("نام", max_length=100)
    email = models.EmailField("ایمیل")
    message = models.TextField("پیام")
    created_at = models.DateTimeField("زمان ارسال", auto_now_add=True)
    is_read = models.BooleanField("خوانده‌شده", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"

    def __str__(self):
        return f"{self.name} ({self.email})"


class Category(models.Model):
    name = models.CharField("نام", max_length=60, unique=True)
    slug = models.SlugField("آدرس (انگلیسی)", max_length=80, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField("نام", max_length=60, unique=True)
    slug = models.SlugField("آدرس (انگلیسی)", max_length=80, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "تگ"
        verbose_name_plural = "تگ‌ها"

    def __str__(self):
        return self.name