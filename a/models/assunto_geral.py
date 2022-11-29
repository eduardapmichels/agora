from .base import BaseModel
from django.db import models

class AssuntoGeral(BaseModel):
    """Container para pastas específicas"""
    assunto = models.CharField(max_length = 50, unique = True)
    descricao = models.TextField(null=True, blank = True)

    class Meta():
        """É possível criar objetos AssuntoGeral"""
        abstract = False
    
    def __str__(self):
        """Método de exibição do objeto"""
        return self.assunto