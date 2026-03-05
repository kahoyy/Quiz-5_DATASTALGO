from django.shortcuts import render
from .products import products

from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def getRoutes(request):
    routes = [
        {'name': 'API Root', 'method': 'GET', 'path': '/api/v1/'},
        {'name': 'Create Conversation', 'method': 'POST', 'path': '/api/v1/conversation/'},
        {'name': 'List Conversations', 'method': 'GET', 'path': '/api/v1/conversations/'},
        {'name': 'Conversation Detail', 'method': 'GET', 'path': '/api/v1/conversations/<id>/'},
        {'name': 'Signup', 'method': 'POST', 'path': '/api/v1/auth/signup/'},
        {'name': 'Signin', 'method': 'POST', 'path': '/api/v1/auth/signin/'},
        {'name': 'Products', 'method': 'GET', 'path': '/api/v1/products/'},
    ]
    return Response(routes)


@api_view(['GET'])
def getProducts(request):
    return Response(products)
