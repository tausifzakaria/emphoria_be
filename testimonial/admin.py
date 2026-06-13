from django.contrib import admin
from .models import Testimonial
# Register your models here.
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('organization_name', 'client_designation', 'service_provided', 'service_location', 'rating')
    search_fields = ('organization_name', 'client_designation', 'service_location')
    list_filter = ('service_provided', 'rating')

admin.site.register(Testimonial,TestimonialAdmin)