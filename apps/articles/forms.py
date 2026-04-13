from django import forms

from apps.articles.models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = [
            'title',
            'slug',
            'summary',
            'body',
            'image_resource_file',
            'audio_resource_file',
            'video_resource_file',
            'is_published',
            'is_featured',
        ]
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 3}),
            'body': forms.Textarea(attrs={'rows': 8, 'data-richtext-source': 'true'}),
            'image_resource_file': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'audio_resource_file': forms.ClearableFileInput(attrs={'accept': 'audio/*'}),
            'video_resource_file': forms.ClearableFileInput(attrs={'accept': 'video/*'}),
        }
        help_texts = {
            'slug': 'Optional. Leave blank to auto-generate from the title.',
            'body': 'Use the editor toolbar for bold, underline, lists, and links. You can still use [[term]] to highlight a term.',
            'image_resource_file': 'Upload an image file.',
            'audio_resource_file': 'Upload an audio file.',
            'video_resource_file': 'Upload a video file.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = 'manage-checkbox' if isinstance(field.widget, forms.CheckboxInput) else 'manage-input'
            field.widget.attrs.setdefault('class', css_class)
            field.widget.attrs.setdefault('placeholder', field.label)
