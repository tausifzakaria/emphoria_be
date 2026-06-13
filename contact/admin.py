from django.contrib import admin
from .models import Contact, ContactInfo
# Register your models here.

class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'organization', 'email', 'phone_number', 'service_area')
    search_fields = ('full_name', 'email', 'service_area')
admin.site.register(Contact, ContactAdmin)

class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('emphoria_phone_number', 'emphoria_email', 'emphoria_address')
admin.site.register(ContactInfo, ContactInfoAdmin)
