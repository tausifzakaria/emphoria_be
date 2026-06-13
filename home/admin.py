from django.contrib import admin
from .models import *
# Register your models here.

class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ('title',)

admin.site.register(HeroSection,HeroSectionAdmin)

class PhilosophySectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)

admin.site.register(PhilosophySection,PhilosophySectionAdmin)

class OurValuesAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
admin.site.register(OurValues,OurValuesAdmin)

class OurDifferentiatorAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
admin.site.register(OurDifferentiator,OurDifferentiatorAdmin)

class RegionServedAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
admin.site.register(RegionServed,RegionServedAdmin)

class SafetySectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'lti_in_36_months', 'ppe_compliance', 'toolbox_talks_year')
    search_fields = ('title',)
admin.site.register(SafetySection,SafetySectionAdmin)

class SafetyFrameworkAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
admin.site.register(SafetyFramework,SafetyFrameworkAdmin)

class WhyChooseEmphoriaAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title',)
admin.site.register(WhyChooseEmphoria,WhyChooseEmphoriaAdmin)
