from django.contrib import admin
from django.urls import path, include
from django.conf import settings             # <--- Wajib ada
from django.conf.urls.static import static   # <--- Wajib ada

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
]

# --- BAGIAN INI YANG SERING LUPA DICOPY ---
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)