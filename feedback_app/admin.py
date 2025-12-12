from django.contrib import admin


from .models import Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'rating', 'created_at', 'is_resolved')
    list_filter = ('rating', 'is_resolved', 'created_at')
    search_fields = ('subject', 'message', 'user__username')
