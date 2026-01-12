from django.db import models

# Create your models here.
class adwaid(models.Model):
    name=models.CharField(max_length=250)
    price=models.FloatField()
    stock=models.IntegerField()
    image=models.CharField(max_length=2650)

class offers(models.Model):
    coupen=models.CharField(max_length=40)
    description=models.CharField(max_length=250)
    discount=models.FloatField()
