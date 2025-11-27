from django.db import models

# Create your models here.

class AuthenticationModel(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField()
    password1 = models.CharField 
    password2 = models.CharField()

    def __str__(self):
        return f"{self.username}"
