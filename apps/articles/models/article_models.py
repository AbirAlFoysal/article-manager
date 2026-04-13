from django.db import models
from django.utils.text import slugify

from core.models import BaseModel


class Article(BaseModel):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    hero_title = models.CharField(max_length=255, default='Interactive Teaching Platform')
    hero_subtitle = models.CharField(
        max_length=255,
        blank=True,
        default='Click on highlighted terms to explore multimedia content',
    )
    summary = models.TextField(blank=True)
    body = models.TextField(
        help_text='Use [[term]] inside the article body to highlight important terms.',
    )

    text_resource_label = models.CharField(max_length=100, default='Text')
    text_resource_url = models.URLField(blank=True)
    image_resource_label = models.CharField(max_length=100, default='Image')
    image_resource_file = models.ImageField(upload_to='articles/images/', blank=True)
    audio_resource_label = models.CharField(max_length=100, default='Audio')
    audio_resource_file = models.FileField(upload_to='articles/audio/', blank=True)
    video_resource_label = models.CharField(max_length=100, default='MyVid')
    video_resource_file = models.FileField(upload_to='articles/video/', blank=True)
    youtube_resource_label = models.CharField(max_length=100, default='YouTube')
    youtube_resource_url = models.URLField(blank=True)

    intro_title = models.CharField(max_length=120, default='Introduction')
    intro_content = models.TextField(blank=True)
    detail_title = models.CharField(max_length=120, default='Detailed Explanation')
    detail_content = models.TextField(blank=True)
    resource_title = models.CharField(max_length=120, default='Additional Resources')
    resource_content = models.TextField(blank=True)

    is_published = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        db_table = 'articles_article'
        ordering = ['-is_featured', '-updated_at', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or 'article'
            slug = base_slug
            counter = 1
            while Article.objects.exclude(pk=self.pk).filter(slug=slug).exists():
                counter += 1
                slug = f'{base_slug}-{counter}'
            self.slug = slug

        super().save(*args, **kwargs)

        if self.is_featured:
            Article.objects.exclude(pk=self.pk).update(is_featured=False)

    @property
    def media_cards(self):
        return [
            {
                'label': self.text_resource_label,
                'url': self.text_resource_url,
                'icon': 'A',
                'kind': 'text',
            },
            {
                'label': self.image_resource_label,
                'url': self.image_resource_file.url if self.image_resource_file else '',
                'icon': 'IMG',
                'kind': 'image',
            },
            {
                'label': self.audio_resource_label,
                'url': self.audio_resource_file.url if self.audio_resource_file else '',
                'icon': 'AUD',
                'kind': 'audio',
            },
            {
                'label': self.video_resource_label,
                'url': self.video_resource_file.url if self.video_resource_file else '',
                'icon': 'VID',
                'kind': 'video',
            },
            {
                'label': self.youtube_resource_label,
                'url': self.youtube_resource_url,
                'icon': 'YT',
                'kind': 'youtube',
            },
        ]

    @property
    def accordion_sections(self):
        return [
            {'title': self.intro_title, 'content': self.intro_content},
            {'title': self.detail_title, 'content': self.detail_content},
            {'title': self.resource_title, 'content': self.resource_content},
        ]
