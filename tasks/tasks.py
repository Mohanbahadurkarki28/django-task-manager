from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from .models import Task  

@shared_task
def send_due_date_reminders():
    tomorrow = timezone.now().date() + timezone.timedelta(days=1)
    tasks_due = Task.objects.filter(due_date=tomorrow)
    
    for task in tasks_due:
        user_email = task.user.email  
        if user_email:
            send_mail(
                subject=f"Reminder: Task '{task.title}' is due tomorrow",
                message=f"Hi {task.user.username}, your task '{task.title}' is due on {task.due_date}.",
                from_email='mohankarki86555@gmail.com',  
                recipient_list=[user_email],
                fail_silently=False,
            )
