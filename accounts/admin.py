from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User


class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'get_groups', 'is_active']
    list_filter = ['groups', 'is_active', 'is_staff']
    
    def get_groups(self, obj):
        return ', '.join([g.name for g in obj.groups.all()])
    get_groups.short_description = 'Role'


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
