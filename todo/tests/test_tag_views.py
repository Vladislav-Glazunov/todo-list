from django.test import TestCase
from django.urls import reverse

from todo.models import Tag

TAG_LIST_URL = reverse("todo:tag-list")


class TagViewsTest(TestCase):
    def test_create_tag(self):
        title = {"title": "book"}
        response = self.client.post(
            reverse(
                "todo:tag-create"
            ),
            title
        )
        self.assertRedirects(response, TAG_LIST_URL)
        self.assertTrue(
            Tag.objects.filter(
                title="book"
            ).exists()
        )

    def test_create_tag_duplicate_title_prohibited(self):
        Tag.objects.create(title="shop")
        title = {"title": "shop"}
        response = self.client.post(reverse("todo:tag-create"), title)
        tags_count = Tag.objects.count()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(tags_count, 1)

    def test_update_tag(self):
        tag = Tag.objects.create(title="home")
        title = {"title": "work"}
        response = self.client.post(
            reverse(
                "todo:tag-update", kwargs={"pk": tag.pk}
            ),
            title
        )
        self.assertRedirects(response, TAG_LIST_URL)
        tag.refresh_from_db()
        self.assertEqual(tag.title, "work")

    def test_delete_tag(self):
        tag = Tag.objects.create(title="work")
        response = self.client.post(
            reverse(
                "todo:tag-delete", kwargs={"pk": tag.pk}
            )
        )
        self.assertRedirects(response, TAG_LIST_URL)
        self.assertFalse(Tag.objects.filter(title="work").exists())
