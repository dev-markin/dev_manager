from django.urls import path
from .views import home, criar_projeto, editar_projeto, excluir_projeto
from .views import dashboard

urlpatterns = [
    path('', home, name='home'),
    path('criar/', criar_projeto, name='criar_projeto'),
    path('editar/<int:id>/', editar_projeto, name='editar_projeto'),
    path('excluir/<int:id>/', excluir_projeto, name='excluir_projeto'),
    path('dashboard/', dashboard, name='dashboard')
]
