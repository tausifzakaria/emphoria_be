from django.contrib import admin
from .models import OurCapabilities,WhatWeDeliver,TrackRecord
# Register your models here.

class OurCapabilitiesAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'sub_title')
    search_fields = ('title', 'sub_title')
    list_filter = ('icon',)

admin.site.register(OurCapabilities,OurCapabilitiesAdmin)

class WhatWeDeliverAdmin(admin.ModelAdmin):
    list_display = ('title', 'for_capability')
    search_fields = ('title',)
    list_filter = ('for_capability',)

admin.site.register(WhatWeDeliver,WhatWeDeliverAdmin)

class TrackRecordAdmin(admin.ModelAdmin):
    list_display = ('title', 'for_capability')
    search_fields = ('title',)
    list_filter = ('for_capability',)

admin.site.register(TrackRecord,TrackRecordAdmin)