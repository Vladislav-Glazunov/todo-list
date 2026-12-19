from django.contrib import admin
from django.contrib.admin import site

from todo.forms import TaskForm
from todo.models import Task, Tag


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    form = TaskForm


site.register(Tag)
