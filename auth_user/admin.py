from django.contrib import admin
from .models import *
# Register your models here.
class padmin(admin.ModelAdmin):
    list_display =['pimage']
admin.site.register(profile,padmin)