from django.db import models
# Create your models her
class Person(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    place=models.TextField(null=True,blank=True)
    phone_no=models.CharField(max_length=15)
    email=models.EmailField(unique=True)

    def __str__(self):
        return self.name
    