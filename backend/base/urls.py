from django.urls import path
from . import views
from django.urls import include

urlpatterns = [
    path('', views.getRoutes, name="routes"),
    path('products/', views.getProducts, name="products"),
    # expose conversation routes at the API root so endpoints become:
    # POST  /api/v1/conversation/
    # GET   /api/v1/conversations/
    # GET   /api/v1/conversations/<id>/
    path('', include('conversations.urls')),
    path('auth/', include('authentication.urls')),
]
