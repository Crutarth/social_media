from django import forms
from post.models import Post, Comment

COMMON_INPUT_CLASSES = (
    "w-full px-4 py-2 rounded-lg "
    "bg-darkMatte border border-gray-700 "
    "text-gray-200 placeholder-gray-500 "
    "focus:outline-none focus:ring-2 focus:ring-orangeAccent"
)


class PostForm(forms.ModelForm):
    image = forms.ImageField()
    caption = forms.CharField(widget=forms.TextInput(attrs={'class':COMMON_INPUT_CLASSES}))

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
    cmmt = forms.CharField(widget=forms.TextInput(attrs={'class':COMMON_INPUT_CLASSES}))

    class Meta:
        model = Comment
        fields = ['cmmt',]

    def clean(self):
        cleaned_data = super().clean()
        cmmt =self.cleaned_data.get('cmmt')
        return cleaned_data