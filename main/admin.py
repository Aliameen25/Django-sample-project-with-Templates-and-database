
from django.contrib import admin
from .models import Contact

# Change Admin Panel Titles
admin.site.site_header = "Deepvision.ai Administration"      # Top left title
admin.site.site_title = "Deepvision.ai Admin"                 # Browser tab title
admin.site.index_title = "Welcome to Deepvision.ai Admin"    # "Site administration" text

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')