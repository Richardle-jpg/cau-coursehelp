from django.contrib import admin
from .models import Teacher, Comment


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('id', 'college', 'course', 'name')
    search_fields = ('name', 'course')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('teacher', 'semester', 'date', 'rating', 'content')
    list_filter = ('semester', 'rating')


from django.contrib import admin

# Register your models here.
