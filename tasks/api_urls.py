from django.urls import path
from . import api_views
from . import views


urlpatterns = [
    path('tasks/', api_views.TaskListCreate.as_view(), name='api-task-list-create'),
    path('tasks/<int:pk>/', api_views.TaskDetail.as_view(), name='api-task-detail'),
    
]