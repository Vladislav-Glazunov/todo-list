from django.test import TestCase
from django.urls import reverse

from todo.models import Task

TASK_LIST_URL = reverse("todo:index")


class TaskViewsTest(TestCase):
    def test_create_task(self):
        content = {"content": "Buy 3 carrots and 1 pineapple"}
        response = self.client.post(reverse("todo:task-create"), content)
        self.assertRedirects(response, TASK_LIST_URL)
        self.assertTrue(
            Task.objects.filter(
                content="Buy 3 carrots and 1 pineapple"
            ).exists()
        )

    def test_update_task(self):
        task = Task.objects.create(
            content="Buy a kilogram of buckwheat",
        )
        content = {"content": "Buy 2 kilograms of rice"}
        response = self.client.post(
            reverse(
                "todo:task-update", kwargs={"pk": task.pk}
            ),
            content
        )
        self.assertRedirects(response, TASK_LIST_URL)
        task.refresh_from_db()
        self.assertEqual(task.content, "Buy 2 kilograms of rice")

    def test_delete_task(self):
        task = Task.objects.create(
            content="Clean Windows"
        )
        response = self.client.post(
            reverse(
                "todo:task-delete", kwargs={"pk": task.pk}
            )
        )
        self.assertRedirects(response, TASK_LIST_URL)
        self.assertFalse(Task.objects.filter(content="Clean Windows").exists())

    def test_change_task_status(self):
        task = Task.objects.create(
            content="Watch Home Alone 3",
        )
        response = self.client.post(
            reverse(
                "todo:change-task-status", kwargs={"pk": task.pk}
            )
        )
        self.assertRedirects(response, TASK_LIST_URL)
        task.refresh_from_db()
        self.assertTrue(task.done)

    def test_change_task_status_get_prohibited(self):
        task = Task.objects.create(
            content="Watch Everybody Hates Chris",
        )
        response = self.client.get(
            reverse(
                "todo:change-task-status", kwargs={"pk": task.pk}
            )
        )
        self.assertEqual(response.status_code, 405)
