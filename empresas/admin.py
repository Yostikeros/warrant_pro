from django.contrib import admin

from .models import Empresa


@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "slug", "ruc", "activa", "created_at")
    list_filter = ("activa", "created_at")
    search_fields = ("nombre", "slug", "ruc")
    prepopulated_fields = {"slug": ("nombre",)}
