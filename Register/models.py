from django.db import models

# Create your models here.
class Register_Master(models.Model):
    Name=models.CharField(max_length=30)
    Email=models.CharField(max_length=50,primary_key=True)
    Password=models.CharField(max_length=30)
    Mobile=models.CharField(max_length=30)
    Gender=models.CharField(max_length=20)
    DOB=models.DateField()
    Address=models.CharField(max_length=40)
    Role_name=models.CharField(max_length=30)
    status=models.IntegerField(default=0)
    def __str__(self):
        return self.Name

class Profile_Master(models.Model):
    Email=models.ForeignKey(Register_Master,on_delete=models.CASCADE)
    Image=models.ImageField(upload_to='Image/')
    Document=models.FileField(upload_to='Document/')
    Course=models.FileField(upload_to='Course/')

