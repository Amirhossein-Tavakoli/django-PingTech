from django import forms

from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ("title", "summary", "category", "tags", "image", "body")
        widgets = {
            "tags": forms.CheckboxSelectMultiple,
            "body": forms.Textarea(attrs={"rows": 14}),
        }