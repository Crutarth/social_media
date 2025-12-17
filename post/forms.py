from django import forms
from post.models import Post, Like, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'caption']

    def clean(self):
        cleaned_data = super().clean()
        image = self.cleaned_data.get('image')
        caption = self.cleaned_data.get('caption')
        
        if not image:
            raise forms.ValidationError('without image you can not crate post.')
        return cleaned_data
    
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['cmmt',]

    def clean(self):
        cleaned_data = super().clean()
        cmmt =self.cleaned_data.get('cmmt')
        return cleaned_data