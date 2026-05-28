from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin

admin.site.site_header = "West African Union University"
admin.site.site_title = "WAUU Admin Portal"
admin.site.index_title = "University Management System"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)