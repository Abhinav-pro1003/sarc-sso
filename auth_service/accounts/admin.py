from django.contrib import admin
from .models import Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("username", "name", "roll_number", "hostel_number", "created_at")
    search_fields = ("username", "roll_number", "name")
