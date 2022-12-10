import django_filters
from .models import *
from django_filters import CharFilter, DateFilter

class TextoFilter(django_filters.FilterSet):
    titulo = CharFilter(field_name = 'titulo', lookup_expr = 'icontains', label = 'Título')
    nomeautor = CharFilter(field_name = 'user__first_name', lookup_expr = 'icontains', label = 'Nome do autor')
    sobreautor =CharFilter(field_name = 'user__last_name', lookup_expr = 'icontains', label = 'Sobrenome do autor')
    ano = DateFilter(field_name='ano_publicacao', lookup_expr='exact', label='Ano de publicacao')
    palavras_chave = CharFilter(field_name='palavras_chave', lookup_expr='icontains', label='Palavras Chave')
    class Meta:
        model = Texto
        fields = ['titulo', 'nomeautor', 'sobreautor', 'ano', 'pasta_tematica', 'curso', 'palavras_chave']