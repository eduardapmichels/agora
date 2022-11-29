from django.urls import path,include
from . import views

app_name = 'a'

urlpatterns = [
	#/a/autenticacao
	path('cadastro/', views.user_create, name = 'user_create'),
	path('login/', views.user_login, name = 'user_login'),
	path('perfil/<int:user_id>/logout/', views.user_logout, name = 'user_logout'),

	#/a/perfil
	path('perfil/<int:user_id>/', views.user_read, name = 'user_read'),
	path('perfil/<int:user_id>/change_autor/', views.change_autor, name ='change_autor'),
	path('perfil/<int:user_id>/change_professor/', views.change_professor, name ='change_professor'),
]
