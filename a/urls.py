from django.urls import path,include
from . import views

app_name = 'a'

urlpatterns = [
	# /a/autenticacao
	path('cadastro/', views.user_create, name='user_create'),
	path('login/', views.user_login, name='user_login'),
	path('perfil/<int:user_id>/logout/', views.user_logout, name='user_logout'),

	# /a/perfil
	path('perfil/<int:user_id>/', views.user_read, name='user_read'),
	path('perfil/<int:user_id>/change_autor/', views.change_autor, name='change_autor'),
	path('perfil/<int:user_id>/change_professor/', views.change_professor, name='change_professor'),
	path('perfil/<int:user_id>/delete', views.user_delete, name = 'user_delete'),
	path('perfil/<int:user_id>/update', views.user_update, name = 'user_update'),

	# /a/perfil --> links
	path('perfil/<int:user_id>/texto/', views.textos_proprios, name='textos_proprios'),
	path('perfil/<int:user_id>/texto/create/', views.texto_create, name='texto_create'),
	path('perfil/<int:user_id>/texto/<int:texto_id>/publicar/', views.texto_pub, name='texto_pub'),
	path('perfil/<int:user_id>/texto/<int:texto_id>/update/', views.texto_update, name='texto_update'),
	path('perfil/<int:user_id>/texto/<int:texto_id>/delete/', views.texto_delete, name='texto_delete'),
	path('perfil/<int:user_id>/favoritos/', views.favoritos, name='favoritos'),

	#/a/usuarios
	path('usuarios/', views.user_list, name = 'user_list'),
	path('usuarios/delete/<int:user_id>/', views.user_delete_prof, name = 'user_delete_prof'),
	path('usuarios/update/<int:user_id>/', views.user_update_prof, name = 'user_update_prof'),

	# /a/assunto_geral/
	path('assunto_geral/', views.assuntos_pasta_list, name='assuntos_pasta_list'),
	path('assunto_geral/create/', views.assuntogeral_create, name="assuntogeral_create"),
	path('assunto_geral/<int:assunto_geral_id>/update/',views.assuntogeral_update, name="assuntogeral_update"),
	path('assunto_geral/<int:assunto_geral_id>/delete/',views.assuntogeral_delete, name="assuntogeral_delete"),


	# /a/pasta_tematica/
	path('pasta_tematica/create/', views.pasta_tematica_create, name="pasta_tematica_create"),
	path('pasta_tematica/update/<int:pasta_tematica_id>/', views.pasta_tematica_update, name="pasta_tematica_update"),
	path('pasta_tematica/delete/<int:pasta_tematica_id>/', views.pasta_tematica_delete, name="pasta_tematica_delete"),
	path('assunto_geral/<int:pasta_id>/', views.pasta_texto_list, name='pasta_texto_list'),

	# /a/textos
	path('texto/<int:texto_id>/', views.texto_read, name='texto_read'),
	path('texto/<int:texto_id>/comentar/<int:user_id>/', views.comentario_create, name='comentario_create'),
	path('texto/<int:texto_id>/deletar_comentario/<int:user_id>/<int:comentario_id>/', views.comentario_delete, name='comentario_delete'),
	path('texto/<int:texto_id>/avaliar', views.avaliacao_create, name = 'avaliacao_create'),
	path('texto/<int:texto_id>/deletar_avaliacao/<int:avaliacao_id>/', views.avaliacao_delete, name = 'avaliacao_delete'),
	path('texto/<int:texto_id>/exportar', views.texto_export, name = 'texto_export'),
	path('texto/<int:texto_id>/exportardocx', views.texto_export, name = 'texto_export_docx'),

	#/a/cursos/
	path('curso/', views.curso_list, name='curso_list'),
	path('curso/create', views.curso_create, name='curso_create'),
	path('curso/<int:curso_id>/update', views.curso_update, name='curso_update'),
	path('curso/<int:curso_id>/delete', views.curso_delete, name='curso_delete'),

	#/a/textofiltro
	path('textos/', views.texto_filter, name = 'texto_filter'),


	#/a/autores
	path('autores/', views.autores_texto_list, name = 'autores_texto_list'),
	path('autores/favoritar/<int:autor_id>/', views.adicionar_autor_favorito, name = 'adicionar_autor_favorito'),
	path('autores/removerfavorito/<int:autor_id>/', views.remover_autor_favorito, name = 'remover_autor_favorito'),
	path('autores/favoritar_texto/<int:texto_id>/', views.adicionar_texto_favorito, name = 'adicionar_texto_favorito'),
	path('autores/remover_textofavorito/<int:texto_id>/', views.remover_texto_favorito, name = 'remover_texto_favorito'),
]
