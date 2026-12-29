from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from src.infrastructure.database.blog.models import Post


class PostAdminTest(TestCase):
    def test_saved_content_keeps_only_allowed_formatting(self) -> None:
        self.client.force_login(User.objects.create_superuser("admin"))

        self.client.post(
            reverse("admin:blog_post_add"),
            {
                "title": "Rules",
                "slug": "rules",
                "content": (
                    '<h2 style="color: red">Rules</h2><ul><li><p>One</p></li></ul>'
                ),
            },
            secure=True,
        )

        self.assertEqual(
            Post.objects.get().content,
            "<h2>Rules</h2><ul><li><p>One</p></li></ul>",
        )
