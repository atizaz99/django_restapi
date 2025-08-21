from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class ToDo(models.Model):
    objects = None
    slug = models.SlugField(max_length=100, primary_key=True, unique=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todo_user')
    title = models.CharField(max_length=100, verbose_name='Title')
    description = models.TextField(verbose_name='Description')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created Date')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            base_slug = self.slug
            counter = 1
            while ToDo.objects.filter(slug=self.slug).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
