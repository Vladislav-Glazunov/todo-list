from django.test import TestCase

from todo.models import Tag, Task


class ModelTest(TestCase):
    def test_tag_str(self):
        tag = Tag.objects.create(title="shop")
        self.assertEqual(str(tag), tag.title)

    def test_task_str(self):
        task = Task.objects.create(
            content="Buy 2 kilograms of rice",
        )
        self.assertEqual(str(task), task.content)
