from django.db import models
from service.models import OurCapabilities
# Create your models here.
class Projects(models.Model):
    service_provide = models.ForeignKey(OurCapabilities, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='project_images/')
    service_location = models.CharField(max_length=200)
    services_provided_year = models.IntegerField()
    project_cost = models.CharField(max_length=100)
    challeange_case_study = models.TextField()
    execution_case_study = models.TextField()
    results_case_study = models.TextField()
    def __str__(self):
        return self.title