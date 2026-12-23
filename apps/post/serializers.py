from rest_framework import serializers
from apps.user.serializers import ResponseUserSerializer
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    user = ResponseUserSerializer(read_only=True)
    class Meta:
        model = Post
        fields = "__all__"