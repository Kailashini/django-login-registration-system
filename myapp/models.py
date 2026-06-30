from django.db import models

# Create your models here.
class detail(models.Model):
    name=models.CharField(max_length=25)
    city=models.TextField()
    img=models.ImageField()

