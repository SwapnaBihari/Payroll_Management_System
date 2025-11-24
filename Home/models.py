from django.db import models

# Create your models here.
class Contact_Master(models.Model):
    Name=models.CharField(max_length=30)
    Email=models.CharField(max_length=30)
    Subject=models.CharField(max_length=40)
    Message=models.CharField(max_length=100)
    def __str__(self):
        return self.Name
