from django.contrib import admin
from .models import JobListing, Application
# Register your models here.

class JobListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'description','location')
    search_fields = ('title', 'location')

admin.site.register(JobListing, JobListingAdmin)

class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'current_job_title', 'years_of_experience', 'which_position_applying_for', 'interest', 'salary_expectation', 'available_for_interview')
    search_fields = ('full_name', 'email', 'which_position_applying_for')
admin.site.register(Application, ApplicationAdmin)