from django import forms
from .models import InstagramPost

class InstagramPostForm(forms.ModelForm):
    class Meta:
        model = InstagramPost
        fields = ['caption', 'image_url']
