from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import JsonResponse, HttpResponse
from django.db.models import Q, Avg, Count, Exists, OuterRef
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Prompt, Rating, Favorite
from .forms import PromptForm, RatingForm, FavoriteForm
from comments.models import Comment
from comments.forms import CommentForm

class PromptListView(ListView):
    model = Prompt
    template_name = 'prompts/prompt_list.html'
    context_object_name = 'prompts'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().annotate(
            avg_rating=Avg('ratings__score'),
            rating_count=Count('ratings')
        )
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            queryset = queryset.annotate(
                is_favorited=Exists(Favorite.objects.filter(prompt=OuterRef('pk'), user=self.request.user))
            )
        search = self.request.GET.get('search', '')
        category = self.request.GET.get('category', '')
        language = self.request.GET.get('language', '')
        sort = self.request.GET.get('sort', 'created_at')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(content__icontains=search) |
                Q(tags__icontains=search)
            )
        if category:
            queryset = queryset.filter(categories__name__icontains=category)
        if language:
            queryset = queryset.filter(language=language)
        # Sorting options
        sort_options = {
            'created_at': '-created_at',
            'title': 'title',
            'rating': '-avg_rating',
            'popular': '-rating_count',
        }
        order_by = sort_options.get(sort, '-created_at')
        return queryset.order_by(order_by)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('search', '')
        context['category_filter'] = self.request.GET.get('category', '')
        context['language_filter'] = self.request.GET.get('language', '')
        context['sort'] = self.request.GET.get('sort', 'created_at')
        return context

class PromptDetailView(DetailView):
    model = Prompt
    template_name = 'prompts/prompt_detail.html'
    context_object_name = 'prompt'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        prompt = self.object
        context['avg_rating'] = prompt.ratings.aggregate(avg=Avg('score'))['avg'] or 0
        context['rating_count'] = prompt.ratings.count()
        context['comments'] = prompt.comments.filter(parent__isnull=True).order_by('-created_at')
        if hasattr(self.request, 'user') and self.request.user.is_authenticated:
            context['user_rating'] = prompt.ratings.filter(user=self.request.user).first()
            context['is_favorited'] = prompt.favorites.filter(user=self.request.user).exists()
        context['rating_form'] = RatingForm()
        context['comment_form'] = CommentForm()
        return context

class PromptCreateView(LoginRequiredMixin, CreateView):
    model = Prompt
    form_class = PromptForm
    template_name = 'prompts/prompt_form.html'
    success_url = reverse_lazy('prompt_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

# HTMX views
@require_POST
def rate_prompt(request, pk):
    prompt = get_object_or_404(Prompt, pk=pk)
    form = RatingForm(request.POST)
    if form.is_valid():
        rating, created = Rating.objects.get_or_create(
            user=request.user,
            prompt=prompt,
            defaults={'score': form.cleaned_data['score']}
        )
        if not created:
            rating.score = form.cleaned_data['score']
            rating.save()
    avg_rating = prompt.ratings.aggregate(avg=Avg('score'))['avg'] or 0
    rating_count = prompt.ratings.count()
    html = f'''
    <div class="flex items-center">
        <span class="text-yellow-500 text-lg">★</span>
        <span class="ml-1 text-lg font-semibold">{avg_rating:.1f}</span>
        <span class="ml-1 text-gray-500">({rating_count} ratings)</span>
    </div>
    '''
    return HttpResponse(html)

@require_POST
def toggle_favorite(request, pk):
    from django.urls import reverse
    prompt = get_object_or_404(Prompt, pk=pk)
    favorite, created = Favorite.objects.get_or_create(user=request.user, prompt=prompt)
    if not created:
        favorite.delete()
        is_favorited = False
    else:
        is_favorited = True
    css_class = 'text-red-600' if is_favorited else 'text-gray-400'
    url = reverse('toggle_favorite', args=[pk])
    html = f'''
    <button
        id="favorite-btn"
        hx-post="{url}"
        hx-swap="outerHTML"
        class="text-2xl {css_class} hover:text-red-600">
        ♥
    </button>
    '''
    return HttpResponse(html)
