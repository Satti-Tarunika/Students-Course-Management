from django.db import models
class StudentCourse(models.Model):
    student_name = models.CharField(max_length=100)
    roll_number = models.IntegerField()
    course_name = models.CharField(max_length=100)
    email = models.EmailField()
    image = models.URLField()
    def __str__(self):
        return self.student_name
