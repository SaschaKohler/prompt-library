from django.db import models
from django.contrib.auth.models import User
from prompts.models import Prompt

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    prompt = models.ForeignKey(Prompt, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.user.username} on {self.prompt.title}'

    class Meta:
        indexes = [
            models.Index(fields=['created_at']),
            models.Index(fields=['prompt']),
        ]
