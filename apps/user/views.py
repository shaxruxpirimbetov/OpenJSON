from django.contrib.auth import get_user_model
from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from .permissions import IsMe
from .serializers import UserSerializer, UpdateUserSerializer

User = get_user_model()

class UserListCreateAPIView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        if self.request.method in permissions.SAFE_METHODS:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

class UserDetailAPIView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    permission_classes = [IsMe]

    def get_serializer_class(self):
        if self.request.method == "GET":
            return UserSerializer
        return UpdateUserSerializer

class MeAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response(UserSerializer(request.user).data, status=200)

class AllAPIView(APIView):
    def get(self, request):
        return Response({"detail": "not found"})