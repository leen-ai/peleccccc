from django.db import models

class Student(models.Model):
    school_name = models.CharField(max_length=100)
    school_address = models.CharField(max_length=100)
    honor_received = models.CharField(max_length=50)

    def __str__(self):
        return f'{self.School_name}'