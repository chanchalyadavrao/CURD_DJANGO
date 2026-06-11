from django.db import models

# Create your models here.
class student(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.EmailField()
    Contact=models.IntegerField()
    Course=models.CharField(max_length=50)
    Age=models.IntegerField()
    City=models.CharField(max_length=100, default="Delhi")

    def __str__(self):
        return self.Name
