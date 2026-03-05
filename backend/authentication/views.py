from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User

from .serializers import RegisterSerializer, MyTokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView


@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token_serializer = MyTokenObtainPairSerializer(data={
            'username': request.data.get('username'),
            'password': request.data.get('password')
        })
        # validate to produce tokens and raise on error
        token_serializer.is_valid(raise_exception=True)
        tokens = token_serializer.validated_data
        return Response({'user': RegisterSerializer(user).data, 'tokens': tokens}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
