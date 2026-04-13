from django.urls import path

from apps.articles.views import ArticleHomeView, ArticleManageView

urlpatterns = [
    path('', ArticleHomeView.as_view(), name='articles-home'),
    path('manage/', ArticleManageView.as_view(), name='articles-manage'),
]
