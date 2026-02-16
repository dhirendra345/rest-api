from django.db import models

class Students(models.Model):
    name = models.CharField(max_length =200)
    age = models.IntegerField(max_length=200)
    course = models.CharField(max_length =200)
    
    def __str__(self):
        return self.name
    

# Create your models here.
