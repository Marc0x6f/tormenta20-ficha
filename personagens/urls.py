from django.urls import path

from . import views

app_name = 'personagens'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('novo/', views.PersonagemCreateView.as_view(), name='criar'),
    path('<int:pk>/editar/', views.PersonagemUpdateView.as_view(), name='editar'),
    path('<int:pk>/', views.PersonagemDetailView.as_view(), name='detalhe'),
    path('<int:pk>/pericias/<int:pericia_id>/toggle/', views.toggle_pericia, name='toggle_pericia'),
]
