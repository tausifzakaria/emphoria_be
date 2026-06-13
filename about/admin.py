from django.contrib import admin
from .models import AboutUs, OurMission, OurVision
# Register your models here.

class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)

admin.site.register(AboutUs, AboutUsAdmin)

class OurMissionAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)

admin.site.register(OurMission, OurMissionAdmin)

class OurVisionAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
admin.site.register(OurVision, OurVisionAdmin)
