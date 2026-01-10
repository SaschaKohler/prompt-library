from django.db import models
from django.contrib.auth.models import User
from categories.models import Category

class Prompt(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    # Where/when this prompt is most effective (context, audience, constraints).
    use_case = models.TextField(blank=True)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    categories = models.ManyToManyField(Category, related_name='prompts')
    tags = models.CharField(max_length=500, blank=True)  # comma-separated tags
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['created_at']),
            models.Index(fields=['author']),
        ]

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    prompt = models.ForeignKey(Prompt, on_delete=models.CASCADE, related_name='ratings')
    score = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'prompt')
        indexes = [
            models.Index(fields=['score']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f'{self.user.username} rated {self.prompt.title} {self.score}'

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    prompt = models.ForeignKey(Prompt, on_delete=models.CASCADE, related_name='favorites')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'prompt')
        indexes = [
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f'{self.user.username} favorited {self.prompt.title}'
