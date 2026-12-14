
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('cultivos.urls')),
    path('cuentas/', include('cuentas.urls')),
    path('cuentas/', include('django.contrib.auth.urls')),
]
