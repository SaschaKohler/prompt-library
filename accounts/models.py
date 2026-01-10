from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name=_('User'))
    bio = models.TextField(blank=True, verbose_name=_('Bio'))
    avatar = models.ImageField(upload_to='avatars/', blank=True, verbose_name=_('Avatar'))

    def __str__(self):
        return self.user.username
