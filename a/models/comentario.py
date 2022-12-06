from .base import BaseModel
from django.db import models
from .texto import Texto
from django.contrib.auth.models import User

class Comentario(BaseModel):
    """Container para pastas específicas"""
    texto = models.ForeignKey(Texto, default=True,  on_delete = models.CASCADE)
    user = models.ForeignKey(User, on_delete = models.CASCADE, null = True, blank = False)
    descricao = models.TextField()

    class Meta():
        """É possível criar objetos AssuntoGeral"""
        abstract = False
    
    def __str__(self):
        """Método de exibição do objeto"""
        return self.descricao