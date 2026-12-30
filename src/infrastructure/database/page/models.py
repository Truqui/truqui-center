from django.conf import settings
from django.db import models
from django_prose_editor.fields import ProseEditorField, create_sanitizer

from src.infrastructure.utils.rich_text import complete_links


class Page(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    content = ProseEditorField(
        extensions=settings.RICH_TEXT_EXTENSIONS,
        # Applied from last to first.
        sanitize=[complete_links, create_sanitizer],
    )
    description = models.CharField(max_length=255, blank=True)
    banner = models.ImageField(upload_to="pages/banners/", blank=True)
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.title
