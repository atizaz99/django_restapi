from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import ToDo
from .serializers import TodoSerializer


class ToDoView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, todoSlug=None):
        user = request.user
        if todoSlug:
            # Retrieve a specific ToDo for the authenticated user
            todo = get_object_or_404(ToDo, slug=todoSlug, user=user)
            serializer = TodoSerializer(todo)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            # List all ToDos for the authenticated user
            todo_list = ToDo.objects.filter(user=user).select_related('user')
            if not todo_list.exists():
                return Response({'message': 'No ToDos exist for the current user'}, status=status.HTTP_200_OK)
            serializer = TodoSerializer(todo_list, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TodoSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, todoSlug):
        user = request.user
        todo = get_object_or_404(ToDo, slug=todoSlug, user=user)
        serializer = TodoSerializer(todo, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, todoSlug):
        user = request.user
        todo = get_object_or_404(ToDo, slug=todoSlug, user=user)
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
