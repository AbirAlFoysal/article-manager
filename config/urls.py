from django.conf import settings
from django.contrib import admin
from django.conf.urls.static import static
from django.http import JsonResponse
from django.urls import include, path


def health_check(_request):
    return JsonResponse({'status': 'healthy', 'service': 'articles'})

urlpatterns = [
    path('', include('apps.articles.urls')),
    path('health/', health_check, name='health-check'),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
