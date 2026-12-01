from django.urls import path
from .views import  SendMessageView, ProjectMessageListView, MarkMessageAsReadView

urlpatterns = [
    path('send/', SendMessageView.as_view(), name='send-message'),
    path('project/<int:project_id>/', ProjectMessageListView.as_view(), name='project-messages'),
    path( '<int:message_id>/read/',MarkMessageAsReadView.as_view(),name='mark-message-read'),
]