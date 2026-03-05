from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def chat_view(request):
    # Create a conversation and an initial message
    title = request.data.get('title', '')
    conversation = Conversation.objects.create(title=title, user=None)

    msg_role = request.data.get('role', 'user')
    msg_content = request.data.get('content', '')
    if msg_content:
        Message.objects.create(conversation=conversation, role=msg_role, content=msg_content)

    serializer = ConversationSerializer(conversation)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def conversation_list_view(request):
    conversations = Conversation.objects.all().order_by('-updated_at')
    serializer = ConversationSerializer(conversations, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def conversation_detail_view(request, pk):
    try:
        conversation = Conversation.objects.get(pk=pk)
    except Conversation.DoesNotExist:
        return Response({'detail': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)

    serializer = ConversationSerializer(conversation)
    return Response(serializer.data)
