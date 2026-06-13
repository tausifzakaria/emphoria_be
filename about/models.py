from django.db import models

# Create your models here.
class AboutUs(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    banner_image = models.ImageField(upload_to='about_images/')
    def __str__(self):
        return self.title
    
class OurMission(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    image_1 = models.ImageField(upload_to='mission_images/')
    image_2 = models.ImageField(upload_to='mission_images/')
    image_3 = models.ImageField(upload_to='mission_images/')
    def __str__(self):
        return self.title

class OurVision(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    image_1 = models.ImageField(upload_to='vision_images/')
    image_2 = models.ImageField(upload_to='vision_images/')
    image_3 = models.ImageField(upload_to='vision_images/')
    def __str__(self):
        return self.title