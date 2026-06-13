from django.db import models

# Create your models here.
class Client(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='client_logos/')

    def __str__(self):
        return self.name