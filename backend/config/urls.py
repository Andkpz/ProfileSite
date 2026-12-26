from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Portfolio CMS"
admin.site.site_title = "Portfolio CMS"
admin.site.index_title = "Управление портфолио"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("portfolio.urls")),
]
