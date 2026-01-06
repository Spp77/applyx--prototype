from django.contrib import admin
from .models import Company

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'location', 'is_active', 'created_at')
    search_fields = ('name', 'location')
    list_filter = ('is_active', 'created_at')
    readonly_fields = ('created_at', 'updated_at')
