from django.urls import path
from .views import register_view, MyTokenObtainPairView

urlpatterns = [
    path('signup/', register_view, name='signup'),
    path('signin/', MyTokenObtainPairView.as_view(), name='signin'),
]
