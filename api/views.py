from rest_framework import viewsets
from .models import Teacher, Comment
from .serializers import TeacherSerializer, CommentSerializer


class TeacherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    pagination_class = None


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def perform_create(self, serializer):
        # 把 teacher-id 传过来即可
        serializer.save()


from django.shortcuts import render

# Create your views here.
