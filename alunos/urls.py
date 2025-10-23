from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_alunos, name='lista_alunos'),
    path('novo/', views.aluno_criar, name='aluno_criar'),
    path('<int:id>/', views.aluno_detalhe, name='aluno_detalhe'),
    path('<int:id>/editar/', views.aluno_atualizar, name='aluno_atualizar'),
    path('<int:id>/deletar/', views.aluno_deletar, name='aluno_deletar'),
]
