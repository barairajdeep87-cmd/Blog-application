from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Post, Comment, Category

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Enter your email'}))
    first_name = forms.CharField(max_length=30, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'First Name'}))
    last_name = forms.CharField(max_length=30, required=False, widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Last Name'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name not in ['email', 'first_name', 'last_name']:
                field.widget.attrs['class'] = 'form-input'
                field.widget.attrs['placeholder'] = field_name.replace('_', ' ').capitalize()


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'category', 'summary', 'content', 'cover_image', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter post title...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'summary': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Write a brief teaser summary...'}),
            'content': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Write your rich blog content here...'}),
            'cover_image': forms.ClearableFileInput(attrs={'class': 'form-file-input'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author_name', 'email', 'body']
        widgets = {
            'author_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your Name (if guest)'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Your Email (optional)'}),
            'body': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Write your comment here...'}),
        }

    def __init__(self, *args, **kwargs):
        # We can pass user context to hide guest name/email fields if they are logged in
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user and user.is_authenticated:
            self.fields.pop('author_name')
            self.fields.pop('email')
        else:
            self.fields['author_name'].required = True
