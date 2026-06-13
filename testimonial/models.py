from django.db import models
from service.models import OurCapabilities
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.
class Testimonial(models.Model):
    organization_name = models.CharField(max_length=200)
    client_designation = models.CharField(max_length=200)
    service_provided = models.ForeignKey(OurCapabilities, on_delete=models.CASCADE)
    service_location = models.CharField(max_length=200)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    testimonial_text = models.TextField()