from django.contrib import admin
from a.models.usuario import Usuario
from a.models.assunto_geral import AssuntoGeral
from a.models.pasta_tematica import PastaTematica
from a.models.curso import Curso
from a.models.texto import Texto
from a.models.avaliacao import Avaliacao
from a.models.comentario import Comentario

# Register your models here.
admin.site.register(Usuario)
admin.site.register(AssuntoGeral)
admin.site.register(PastaTematica)
admin.site.register(Curso)
admin.site.register(Texto)
admin.site.register(Avaliacao)
admin.site.register(Comentario)