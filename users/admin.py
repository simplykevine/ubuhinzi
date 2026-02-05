from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'name', 'gender', 'preferred_language', 'created_at')
    list_filter = ('gender', 'preferred_language')
    search_fields = ('name', 'phone_number')