from django.db import models

class BaseModel(models.Model):
	"""Classe base"""
	class Meta:
		abstract = True
		app_label = 'a'