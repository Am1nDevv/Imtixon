from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('imtixon/', include('imtixon.urls', namespace='imtixon')),
]
