from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from prompts.models import Prompt

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('User'))
    prompt = models.ForeignKey(Prompt, on_delete=models.CASCADE, related_name='comments', verbose_name=_('Prompt'))
    content = models.TextField(verbose_name=_('Content'))
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies', verbose_name=_('Parent Comment'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('Created At'))

    def __str__(self):
        return f'Comment by {self.user.username} on {self.prompt.title}'

    class Meta:
        indexes = [
            models.Index(fields=['created_at']),
            models.Index(fields=['prompt']),
        ]
