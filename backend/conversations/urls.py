from django.urls import path
from . import views

urlpatterns = [
    path('conversation/', views.chat_view, name='chat'),
    path('conversations/', views.conversation_list_view, name='conversations-list'),
    path('conversations/<int:pk>/', views.conversation_detail_view, name='conversations-detail'),
]
