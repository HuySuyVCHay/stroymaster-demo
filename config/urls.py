from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "СтройМастер — управление сайтом"
admin.site.site_title = "СтройМастер"
admin.site.index_title = "Содержимое сайта"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("site_app.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
