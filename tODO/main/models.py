from django.db import models
from django.contrib.auth.models import User

class Todo(models.Model):
    user = models.ForeignKey(User,on_delete=models.SET_NULL, null=True, blank=True)
    task = models.CharField(max_length=150)
    status = models.CharField(max_length=20)
