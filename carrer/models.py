from django.db import models

# Create your models here.
class JobListing(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.title
    

class Application(models.Model):
    job_listing = models.ForeignKey(JobListing, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    current_job_title = models.CharField(max_length=200)
    years_of_experience = models.IntegerField()
    which_position_applying_for = models.CharField(max_length=200)
    interest = models.TextField()
    salary_expectation = models.CharField(max_length=100)
    available_for_interview = models.BooleanField(default=False)
    resume = models.FileField(upload_to='resumes/')

    def __str__(self):
        return f"{self.full_name} - {self.job_listing.title}"