from django.contrib import admin
from .models import State, District, News


@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ['name', 'state']
    list_filter = ['state']
    search_fields = ['name', 'state__name']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'state', 'district', 'uploaded_by', 'created_at']
    list_filter = ['state', 'district', 'created_at']
    search_fields = ['title', 'description']
    readonly_fields = ['uploaded_by', 'created_at', 'updated_at']
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)
