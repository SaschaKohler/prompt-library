from django.views.generic import TemplateView
from django.db.models import Avg
from prompts.models import Prompt

class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Featured prompts: top rated or recent
        featured_prompts = Prompt.objects.annotate(
            avg_rating=Avg('ratings__score')
        ).order_by('-avg_rating', '-created_at')[:6]
        context['featured_prompts'] = featured_prompts
        return context