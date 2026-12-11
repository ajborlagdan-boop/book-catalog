from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "description", "cover_image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter book title"}),
            "author": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter author name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Write a short description"}),
            "cover_image": forms.ClearableFileInput(attrs={"class": "form-control", "accept": "image/*"}),
        }
