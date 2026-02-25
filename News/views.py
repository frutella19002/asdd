from django.shortcuts import render, get_object_or_404
from django.utils import timezone

from .models import News
from datetime import datetime
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django_filters.views import FilterView
from .models import Post
from .filters import PostFilter
from .forms import PostForm

def news_list(request):
    news = News.objects.all().order_by('-create_time')
    return render(request, 'News.html', {'news': news})


def news_detail(request, id):
    news_item = get_object_or_404(News, id=id)
    return render(request, 'News_detail.html', {'news': news_item})




class PostList(FilterView):
    model = Post
    ordering = '-pub_date'
    template_name = 'news.html'
    context_object_name = 'news'
    paginate_by = 10
    filterset_class = PostFilter
class PostDetail(DetailView):
    model = Post
    template_name = 'post_detail.html'
    context_object_name = 'post'
class NewsList(ListView):
    model = Post
    ordering = '-created_at'
    template_name = 'news.html'
    context_object_name = 'news'
    paginate_by = 10
    allow_empty_first_page = True

    def get_queryset(self):
        queryset = super().get_queryset()
        self.filterset = PostFilter(self.request.GET, queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        return context
class PostCreateView(CreateView):
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news')

    def form_valid(self, form):
        form.instance.is_article = False
        form.instance.type = 'news'
        form.instance.created_at = timezone.now()
        return super().form_valid(form)

class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('news')


class ArticleCreateView(CreateView):
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news')

    def form_valid(self, form):
        form.instance.is_article = True
        form.instance.type = 'article'
        form.instance.created_at = timezone.now()
        return super().form_valid(form)

class ArticleUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    def get_queryset(self):
        return Post.objects.filter(is_article=True)

class ArticleDeleteView(DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('news')

    def get_queryset(self):
        return Post.objects.filter(is_article=True)

