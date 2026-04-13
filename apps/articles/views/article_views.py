from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View

from apps.articles.forms import ArticleForm
from apps.articles.models import Article


class ArticleHomeView(View):
    template_name = 'articles/home.html'

    def get(self, request):
        published_articles = Article.objects.filter(is_published=True)
        selected_slug = request.GET.get('article')

        if selected_slug:
            article = get_object_or_404(published_articles, slug=selected_slug)
        else:
            article = published_articles.filter(is_featured=True).first() or published_articles.first()

        return render(
            request,
            self.template_name,
            {
                'article': article,
                'article_list': published_articles[:8],
            },
        )


class ArticleManageView(View):
    template_name = 'articles/manage.html'

    def get(self, request):
        article = self._get_edit_target(request)
        form = ArticleForm(instance=article)
        return render(request, self.template_name, self._context(form, article))

    def post(self, request):
        article = self._get_edit_target(request)
        form = ArticleForm(request.POST, request.FILES, instance=article)

        if form.is_valid():
            saved_article = form.save()
            messages.success(
                request,
                f"Article {'updated' if article else 'created'} successfully.",
            )
            return redirect(f"{request.path}?edit={saved_article.pk}")

        return render(request, self.template_name, self._context(form, article))

    def _get_edit_target(self, request):
        article_id = request.GET.get('edit') or request.POST.get('article_id')
        if not article_id:
            return None
        return get_object_or_404(Article, pk=article_id)

    def _context(self, form, article):
        return {
            'form': form,
            'selected_article': article,
            'articles': Article.objects.all(),
        }
