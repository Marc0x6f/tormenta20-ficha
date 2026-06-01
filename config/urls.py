from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from personagens.views import RegisterView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/register/', RegisterView.as_view(), name='register'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('personagens.urls')),
]
