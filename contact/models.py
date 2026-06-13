from django.db import models

# Create your models here.
class Contact(models.Model):
    full_name = models.CharField(max_length=200)
    organization = models.TextField()
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    service_area = models.CharField(max_length=200)
    project_brefing = models.TextField()

    def __str__(self):
        return self.full_name
    
class ContactInfo(models.Model):
    emphoria_phone_number = models.CharField(max_length=20)
    emphoria_email = models.EmailField()
    emphoria_address = models.TextField()

    commitment_title_1 = models.CharField(max_length=200)
    commitment_title_2 = models.CharField(max_length=200)
    commitment_title_3 = models.CharField(max_length=200)
    commitment_title_4 = models.CharField(max_length=200)

    def __str__(self):
        return self.emphoria_phone_number