from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Homepage
    path("", views.homepage, name="homepage"),

    # Authentication
    path("register/", views.register, name="register"),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="todo/login.html"
        ),
        name="login",
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(
            next_page=reverse_lazy("homepage")
        ),
        name="logout",
    ),

    # Dashboard
    path("dashboard/", views.dashboard, name="dashboard"),

    # Task CRUD
    path("tasks/", views.task_list, name="task_list"),
    path("task/<int:pk>/", views.task_detail, name="task_detail"),
    path("add/", views.add_task, name="add_task"),
    path("edit/<int:pk>/", views.edit_task, name="edit_task"),
    path("delete/<int:pk>/", views.delete_task, name="delete_task"),

    # User Profile
    path("profile/", views.profile, name="profile"),
]