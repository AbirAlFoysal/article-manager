from django.db import migrations


def seed_sample_article(apps, schema_editor):
    Article = apps.get_model('articles', 'Article')

    if Article.objects.exists():
        return

    Article.objects.create(
        title='News Article with Interactive Elements',
        slug='news-article-with-interactive-elements',
        hero_title='Interactive Teaching Platform',
        hero_subtitle='Click on highlighted terms to explore multimedia content',
        summary='A sample interactive article layout with multimedia cards and expandable learning notes.',
        body=(
            'Bangladesh continues to explore new approaches to digital education and community storytelling. '
            'Teachers can use [[interactive terms]] inside the lesson text so learners quickly notice key ideas.\n\n'
            'This sample page is designed so you can connect [[text]], [[image]], [[audio]], [[video]], or [[YouTube]] '
            'resources directly from the article experience.'
        ),
        text_resource_label='Text',
        text_resource_url='https://example.com/text-resource',
        image_resource_label='Image',
        image_resource_url='https://example.com/image-resource',
        audio_resource_label='Audio',
        audio_resource_url='https://example.com/audio-resource',
        video_resource_label='MyVid',
        video_resource_url='https://example.com/video-resource',
        youtube_resource_label='YouTube',
        youtube_resource_url='https://youtube.com/',
        intro_title='Introduction',
        intro_content='Use this section for a short overview, context, or lesson objective related to the article.',
        detail_title='Detailed Explanation',
        detail_content='Expand this block with deeper interpretation, class notes, or guided discussion prompts.',
        resource_title='Additional Resources',
        resource_content='Add references, follow-up reading, worksheet links, or practice material here.',
        is_published=True,
        is_featured=True,
    )


def unseed_sample_article(apps, schema_editor):
    Article = apps.get_model('articles', 'Article')
    Article.objects.filter(slug='news-article-with-interactive-elements').delete()


class Migration(migrations.Migration):
    dependencies = [
        ('articles', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_sample_article, unseed_sample_article),
    ]
