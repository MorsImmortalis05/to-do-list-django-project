from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from app.forms import TaskForm
from app.models import Task, Tag


def index(request):
    tasks = Task.objects.all()
    context = {
        "tasks": tasks
    }
    return render(request, "app/index.html", context=context)


class TagListView(generic.ListView):
    model = Tag
    context_object_name = "tag_list"
    template_name = "app/tag_list.html"


class TagCreateView(generic.CreateView):
    model = Tag
    context_object_name = "tag_form"
    fields = "__all__"
    success_url = reverse_lazy("app:tag_list")
    template_name = "app/tag_form.html"


class TaskCreateView(generic.CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("app:index")
    template_name = "app/task_form.html"


class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("app:task_list")
    template_name = "app/task_form.html"


class TagUpdateView(generic.UpdateView):
    model = Tag
    fields = "__all__"
    success_url = reverse_lazy("app:tag_list")
    template_name = "app/task_form.html"


class TagDeleteView(generic.DeleteView):
    model = Tag
    success_url = reverse_lazy("app:tag_list")
    template_name = "app/tag_confirm_delete.html"

class TaskDeleteView(generic.DeleteView):
    model = Task
    success_url = reverse_lazy("app:index")
    template_name = "app/task_confirm_delete.html"

@csrf_exempt
def task_mark_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.done = True
    task.save()
    return redirect('app:index')

@csrf_exempt
def task_mark_not_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.done = False
    task.save()
    return redirect('app:index')
