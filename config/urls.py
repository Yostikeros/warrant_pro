from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("empresas/", include("empresas.urls")),
    path("solicitudes/", include("solicitudes.urls")),
    path("warrants/", include("warrants.urls")),
    path("reportes/", include("reportes.urls")),
]
