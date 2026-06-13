from django.contrib import admin
from .models import Projects
# Register your models here.

class ProjectsAdmin(admin.ModelAdmin):
    list_display = ('title', 'service_provide', 'service_location', 'services_provided_year', 'project_cost')
    search_fields = ('title', 'service_location')
    list_filter = ('service_provide', 'services_provided_year')

admin.site.register(Projects,ProjectsAdmin)