from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Task
from .forms import TaskForm, RegisterForm


# -------------------------
# Homepage
# -------------------------
def homepage(request):
    return render(request, "todo/homepage.html")


# -------------------------
# Register
# -------------------------
def register(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")

    else:
        form = RegisterForm()

    return render(request, "todo/register.html", {
        "form": form
    })


# -------------------------
# Dashboard
# -------------------------
@login_required
def dashboard(request):

    search = request.GET.get("search")

    tasks = Task.objects.filter(user=request.user)

    if search:
        tasks = tasks.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    total = tasks.count()
    completed = tasks.filter(completed=True).count()
    pending = tasks.filter(completed=False).count()
    high = tasks.filter(priority="High").count()

    progress = 0

    if total > 0:
        progress = int((completed / total) * 100)

    context = {
        "tasks": tasks,
        "total": total,
        "completed": completed,
        "pending": pending,
        "high": high,
        "progress": progress,
        "search": search,
    }

    return render(request, "todo/dashboard.html", context)


# -------------------------
# Profile
# -------------------------
@login_required
def profile(request):
    return render(request, "todo/profile.html")


# -------------------------
# Task List
# -------------------------
@login_required
def task_list(request):

    tasks = Task.objects.filter(user=request.user)

    return render(request, "todo/task_list.html", {
        "tasks": tasks
    })


# -------------------------
# Task Detail
# -------------------------
@login_required
def task_detail(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    return render(request, "todo/task_detail.html", {
        "task": task
    })


# -------------------------
# Add Task
# -------------------------
@login_required
def add_task(request):

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)
            task.user = request.user
            task.completed = task.status == "Completed"
            task.save()

            return redirect("dashboard")

    else:
        form = TaskForm()

    return render(request, "todo/add_task.html", {
        "form": form
    })


# -------------------------
# Edit Task
# -------------------------
@login_required
def edit_task(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == "POST":

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():

            task = form.save(commit=False)
            task.completed = task.status == "Completed"
            task.save()

            return redirect("dashboard")

    else:
        form = TaskForm(instance=task)

    return render(request, "todo/edit_task.html", {
        "form": form
    })


# -------------------------
# Delete Task
# -------------------------
@login_required
def delete_task(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == "POST":
        task.delete()
        return redirect("dashboard")

    return render(request, "todo/delete_task.html", {
        "task": task
    })