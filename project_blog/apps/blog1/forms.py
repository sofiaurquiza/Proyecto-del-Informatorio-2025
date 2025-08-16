from .models import Post 
from django  import forms
from django.forms import ModelForm

class CreatePostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'

class UpdatePostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titulo', 'contenido', 'imagen']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }