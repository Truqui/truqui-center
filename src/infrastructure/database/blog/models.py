from django.conf import settings
from django.db import models
from django_prose_editor.fields import ProseEditorField


class Post(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    content = ProseEditorField(extensions=settings.RICH_TEXT_EXTENSIONS, sanitize=True)
    excerpt = models.CharField(max_length=500, blank=True)
    banner = models.ImageField(upload_to="blog/banners/", blank=True)
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.title
