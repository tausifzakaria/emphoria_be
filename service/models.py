from django.db import models

# Create your models here.
ICON_CHOICES = [
    ('EPC', 'EPC'),
    ('Operations & Maintenance', 'Operations & Maintenance'),
    ('Logistics & Supply Chain', 'Logistics & Supply Chain'),
    ('Renewable Energy Solutions', 'Renewable Energy Solutions'),
    ('Commodities', 'Commodities'),
]

class OurCapabilities(models.Model):
    icon = models.CharField(max_length=100, choices=ICON_CHOICES)
    title = models.CharField(max_length=200)
    sub_title = models.CharField(max_length=200)
    small_description = models.TextField()
    big_description = models.TextField()
    image = models.ImageField(upload_to='capabilities_images/')

    def __str__(self):
        return self.title
    
class WhatWeDeliver(models.Model):
    for_capability = models.ForeignKey(OurCapabilities, on_delete=models.CASCADE, related_name='deliverables')
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title

class TrackRecord(models.Model):
    for_capability = models.ForeignKey(OurCapabilities, on_delete=models.CASCADE, related_name='records')
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title