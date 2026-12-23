from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.db.models import Q
from rest_framework import generics, permissions
from rest_framework.response import Response
from apps.user.permissions import IsMine
from .models import Post
from .serializers import PostSerializer
User = get_user_model()

class PostListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        if self.request.user.is_authenticated and self.request.user.is_superuser:
            return Post.objects.all()
        if self.request.user.is_authenticated:
            return Post.objects.filter(Q(user=self.request.user) | Q(is_publish=True))
        return Post.objects.filter(is_publish=True)

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]
        return [permissions.AllowAny()]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=User.objects.all().last())
        return Response(PostSerializer(serializer.data).data, status=201)

class PostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        if self.request.user.is_authenticated and self.request.user.is_superuser:
            return Post.objects.all()
        if self.request.user.is_authenticated:
            return Post.objects.filter(Q(user=self.request.user) | Q(is_publish=True))
        return Post.objects.filter(is_publish=True)

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.AllowAny()]
        return [IsMine()]