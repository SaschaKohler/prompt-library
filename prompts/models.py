from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from categories.models import Category

class Prompt(models.Model):
    title = models.CharField(max_length=200, verbose_name=_('Title'))
    description = models.TextField(blank=True, verbose_name=_('Description'))
    # Where/when this prompt is most effective (context, audience, constraints).
    use_case = models.TextField(blank=True, verbose_name=_('Use Case'), help_text=_('Where/when this prompt is most effective (context, audience, constraints)'))
    content = models.TextField(verbose_name=_('Content'))
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('Author'))
    categories = models.ManyToManyField(Category, related_name='prompts', verbose_name=_('Categories'))
    tags = models.CharField(max_length=500, blank=True, verbose_name=_('Tags'), help_text=_('Comma-separated tags'))  # comma-separated tags
    language = models.CharField(max_length=2, choices=[('en', _('English')), ('de', _('German'))], default='en', verbose_name=_('Language'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('Updated At'))

    def __str__(self):
        return self.title

    class Meta:
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['created_at']),
            models.Index(fields=['author']),
        ]

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('User'))
    prompt = models.ForeignKey(Prompt, on_delete=models.CASCADE, related_name='ratings', verbose_name=_('Prompt'))
    score = models.IntegerField(choices=[(i, i) for i in range(1, 6)], verbose_name=_('Score'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))

    class Meta:
        unique_together = ('user', 'prompt')
        indexes = [
            models.Index(fields=['score']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f'{self.user.username} rated {self.prompt.title} {self.score}'

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('User'))
    prompt = models.ForeignKey(Prompt, on_delete=models.CASCADE, related_name='favorites', verbose_name=_('Prompt'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))

    class Meta:
        unique_together = ('user', 'prompt')
        indexes = [
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f'{self.user.username} favorited {self.prompt.title}'
