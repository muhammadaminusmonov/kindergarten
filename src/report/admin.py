from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'notified_to', 'notified_at')
    list_filter = ('notified_at',)
    search_fields = ('title', 'content', 'notified_to__username')
    readonly_fields = ('notified_at',)
    ordering = ('-notified_at',)

    fieldsets = (
        (None, {
            'fields': ('title', 'content', 'notified_to')
        }),
        ('Timestamps', {
            'fields': ('notified_at',),
            'classes': ('collapse',),
        }),
    )
