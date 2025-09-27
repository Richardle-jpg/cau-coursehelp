from rest_framework import serializers
from .models import Teacher, Comment

class CommentSerializer(serializers.ModelSerializer):
    rating = serializers.IntegerField(min_value=0, max_value=5)
    class Meta:
        model = Comment
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    class Meta:
        model = Teacher
        fields = ['id','college','course','name','comments']
