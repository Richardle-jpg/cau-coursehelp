from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()


class Teacher(models.Model):
    id = models.CharField(max_length=100, primary_key=True)  # college-course-name
    college = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.college} | {self.course} | {self.name}"


class Comment(models.Model):
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        to_field='id',          
        db_column='teacher_id', # 数据库列名（可选）
        related_name='comments'
    )
    semester = models.CharField(max_length=50, default='2025-秋')
    date = models.DateField(auto_now_add=True)
    content = models.TextField()
    rating = models.PositiveIntegerField()
    author_id = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f'{self.teacher.name} {self.date} {self.rating}'

    


from django.db import models

# Create your models here.
