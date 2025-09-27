from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.decorators import authentication_classes
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import logging
import json
from django.contrib.auth import authenticate, login
from .models import Teacher, Comment
from .serializers import TeacherSerializer, CommentSerializer
import os
from django.http import FileResponse
from django.shortcuts import render

logger = logging.getLogger(__name__)

@csrf_exempt
def guest_auth(request):
    """游客身份：只返回 CSRF 和游客 ID（无账号）"""
    if request.method == 'GET':
        guest_id = request.GET.get('guest_id') or request.COOKIES.get('guest_id') or 'guest_' + os.urandom(4).hex()
        return JsonResponse({
            'guest_id': guest_id,
            'csrftoken': request.META.get('CSRF_COOKIE', '')
        })
    return JsonResponse({'detail': '方法不允许'}, status=405)

@api_view(['GET', 'POST'])
@permission_classes([AllowAny])  # 允许无账号
@csrf_exempt  # 禁用 CSRF 验证
@authentication_classes([])          # ← 新增
def comment_list(request):
    """GET: 全部评论  POST: 提交评论"""
    if request.method == 'GET':
        qs = Comment.objects.all().order_by('-date')
        data = CommentSerializer(qs, many=True).data
        return Response(data)

    # POST：提交
    data = request.data
    comment = Comment.objects.create(
        teacher_id=data['teacher'],
        content=data['content'],
        rating=data['rating'],
        semester=data.get('semester', '2025-秋'),
        author_id=data['author_id'],   # ← 用游客 ID
    )
    return Response({'id': comment.id}, status=201)


@api_view(['GET'])
@permission_classes([AllowAny])
def my_comments(request):
    """只返回「当前游客」的评论"""
    author_id = request.GET.get('author_id')
    if not author_id:
        return Response({'detail': '缺少游客 ID'}, status=400)
    qs = Comment.objects.filter(author_id=author_id).order_by('-date')
    data = CommentSerializer(qs, many=True).data
    return Response(data)


@api_view(['DELETE'])
@permission_classes([AllowAny])
def delete_comment(request, pk):
    """游客只能删自己的评论"""
    comment = get_object_or_404(Comment, id=pk)
    author_id = request.data.get('author_id')
    if comment.author_id != author_id:
        return Response({'detail': '只能删除自己的评论'}, status=403)
    comment.delete()
    return Response(status=204)


class TeacherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    pagination_class = None


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().order_by('-date')
    serializer_class = CommentSerializer

    @csrf_exempt  # 禁用 CSRF 验证
    def perform_create(self, serializer):
        serializer.save(author_id=self.request.GET.get('author_id'))

    def destroy(self, request, *args, **kwargs):
        comment = self.get_object()
        author_id = request.GET.get('author_id')
        if comment.author_id != author_id:
            return Response({'detail': '只能删除自己的评论'}, status=403)
        self.perform_destroy(comment)
        return Response(status=204)

def home(request):
    return render(request, 'frontend/index.html')

@api_view(['GET'])
def search(request):
    kw = request.GET.get('q', '').strip()
    if not kw:
        return Response({'colleges': [], 'courses': [], 'teachers': []})
    colleges = College.objects.filter(name__icontains=kw).values('id', 'name')
    courses  = Course.objects.filter(Q(name__icontains=kw)|Q(code__icontains=kw)).values('id', 'name', 'college_id')
    teachers = Teacher.objects.filter(name__icontains=kw).values('id', 'name', 'course_id', 'college_id')
    return Response({'colleges': list(colleges), 'courses': list(courses), 'teachers': list(teachers)})
