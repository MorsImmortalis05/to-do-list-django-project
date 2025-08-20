from django.urls import path

from app.views import (
    index, TaskCreateView, TagDeleteView, TagListView, TagCreateView,
    TagUpdateView, TaskUpdateView, TaskDeleteView, task_mark_done,
    task_mark_not_done
)


app_name = "app"
urlpatterns = [
    path("", index, name="index"),
    path("tags/",
        TagListView.as_view(),
        name="tag_list",),
    path("task-create/", TaskCreateView.as_view(), name="task_create"),
    path("tag-create/", TagCreateView.as_view(), name="tag_create"),
    path(
        "tags/<int:pk>/update/",
        TagUpdateView.as_view(),
        name="tag_update",
    ),
    path(
        "tasks/<int:pk>/update/",
        TaskUpdateView.as_view(),
        name="task_update",
    ),
    path("tags/<int:pk>/tag-confirm-delete/",
         TagDeleteView.as_view(),
         name="tag_confirm_delete"),
    path("tasks/<int:pk>/task-confirm-delete/",
         TaskDeleteView.as_view(),
         name="task_confirm_delete"),
    path('tasks/<int:pk>/mark-done/', task_mark_done,
         name='task_mark_done'),
    path('tasks/<int:pk>/mark-not-done/', task_mark_not_done,
         name='task_mark_not_done')

    ]