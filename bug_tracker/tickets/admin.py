from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'status', 'created_by', 'created_at']
    list_filter = ['status', 'priority', 'created_by']
    search_fields = ['title', 'description']
    readonly_fields = ['created_by', 'created_at', 'updated_at']