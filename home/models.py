from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.
class HeroSection(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    background_video = models.FileField(upload_to='background_videos/',blank=True)

    foundation_year = models.IntegerField()
    projects_delivered = models.IntegerField()
    states_covered = models.IntegerField()
    workforce = models.IntegerField()
    def __str__(self):
        return self.title
    
class PhilosophySection(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title
    
class OurValues(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title
    
class OurDifferentiator(models.Model):
    title = models.CharField(max_length=200)
    step = models.IntegerField(help_text="Enter the step number from 1 to 7",unique=True, validators=[MinValueValidator(1), MaxValueValidator(7)])
    description = models.TextField()
    proof_point = models.TextField()

    def __str__(self):
        return self.title
    
class RegionServed(models.Model):
    name = models.CharField(max_length=200)
    state = models.CharField(max_length=200,blank=True)
    lat = models.CharField(max_length=200,blank=True)
    lng = models.CharField(max_length=200,blank=True)
    type = models.CharField(max_length=200,blank=True)
    desc = models.CharField(max_length=200,blank=True)
    projects = models.CharField(max_length=200,blank=True)

    def __str__(self):
        return self.name
    
class SafetySection(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    lti_in_36_months = models.IntegerField()
    ppe_compliance = models.IntegerField()
    toolbox_talks_year = models.IntegerField()

    banner_image = models.ImageField(upload_to='safety_images/')
    def __str__(self):
        return self.title
    
class SafetyFramework(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title
    
class WhyChooseEmphoria(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    reason_1_title = models.CharField(max_length=200)
    reason_1_description = models.TextField(max_length=200)
    reason_2_title = models.CharField(max_length=200)
    reason_2_description = models.TextField(max_length=200)
    reason_3_title = models.CharField(max_length=200)
    reason_3_description = models.TextField(max_length=200)
    reason_4_title = models.CharField(max_length=200)
    reason_4_description = models.TextField(max_length=200)
    reason_5_title = models.CharField(max_length=200)
    reason_5_description = models.TextField(max_length=200)
    reason_6_title = models.CharField(max_length=200)
    reason_6_description = models.TextField(max_length=200)
    def __str__(self):
        return self.title