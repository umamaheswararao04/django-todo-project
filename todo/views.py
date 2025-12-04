from django.shortcuts import render, redirect
from .models import Task

def home(request):
    tasks = Task.objects.filter(is_completed=False)
    completed_tasks = Task.objects.filter(is_completed=True)
    return render(request, "home.html", {
        "tasks": tasks,
        "completed_tasks": completed_tasks
    })

def addTask(request):
    if request.method == "POST":
        task = request.POST.get("task")
        Task.objects.create(task=task)
    return redirect("home")

from django.shortcuts import redirect, get_object_or_404
from .models import Task

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.task = request.POST.get('task')
        task.save()
        return redirect('home')

    return render(request, 'edit_task.html', {'task': task})

def mark_as_done(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()
    return redirect('home')


def mark_as_undone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = False
    task.save()
    return redirect('home')
