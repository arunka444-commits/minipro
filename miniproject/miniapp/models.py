from django.db import models

class detailmodel(models.Model):
    name=models.CharField(max_length=255)
    mail=models.CharField(max_length=255)
    phonenumber=models.IntegerField()
    gender=models.CharField(max_length=255)
    patientid=models.IntegerField()
    age=models.IntegerField()
    image = models.ImageField(upload_to='images/')
