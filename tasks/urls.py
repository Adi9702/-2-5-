from django.urls import path
from tasks.views import PingAPIView, InfoAPIView, task_list_create, task_detail, ProjectListCreateView, ProjectDetailView, ProjectTasksView



urlpatterns = [
    path('ping/', PingAPIView.as_view()),
    path('info/', InfoAPIView.as_view()),
    path('tasks/', task_list_create),
    path('tasks/<int:pk>/', task_detail),
    path('projects/', ProjectListCreateView.as_view()),
    path('projects/<int:pk>/', ProjectDetailView.as_view()),
    path('projects/<int:project_id>/tasks/', ProjectTasksView.as_view()),
]