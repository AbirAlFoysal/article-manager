import os


def get_default_settings_module():
    explicit = os.environ.get('DJANGO_SETTINGS_MODULE')
    if explicit:
        return explicit

    if os.environ.get('DJANGO_ENV') == 'production':
        return 'config.settings.production'

    return 'config.settings.development'
