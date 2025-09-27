from rest_framework.routers import DefaultRouter
from . import views
from django.urls import path
from .views import search   
from .views import my_comments

router = DefaultRouter()
router.register(r'teachers', views.TeacherViewSet)
router.register(r'comments', views.CommentViewSet)
urlpatterns = [
    path('search/', views.search, name='search'),   # ← 新增
    path('comments/mine/', views.my_comments, name='my-comments'),
    path('comments/<int:pk>/delete/', views.delete_comment, name='delete-comment'),  # DELETE 自己的
    path('comments/', views.comment_list, name='comment-list'),
    path('guest/', views.guest_auth, name='guest-auth'),
    path('', views.home, name='home'),
    ] + router.urls
