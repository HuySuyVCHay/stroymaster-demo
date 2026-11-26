from django.contrib import admin
from django.utils.html import format_html

from .models import CompanyInfo, Lead, Project, Review, Service


@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "email"]

    def has_add_permission(self, request):
        return not CompanyInfo.objects.exists()


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["title", "price_from", "order", "is_active"]
    list_editable = ["price_from", "order", "is_active"]


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ["preview", "title", "location", "area", "order", "is_active"]
    list_editable = ["order", "is_active"]
    list_display_links = ["preview", "title"]

    @admin.display(description="фото")
    def preview(self, obj):
        if obj.image_after:
            return format_html('<img src="{}" style="height:48px;border-radius:6px">', obj.image_after.url)
        return "—"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["author", "rating", "is_active", "created_at"]
    list_editable = ["is_active"]


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ["name", "phone", "service", "status", "created_at"]
    list_filter = ["status", "service"]
    list_editable = ["status"]
    search_fields = ["name", "phone", "message"]
    readonly_fields = ["created_at"]
