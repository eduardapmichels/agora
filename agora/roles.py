from rolepermissions.roles import AbstractUserRole

class Usuario(AbstractUserRole):
	available_permissions = {'comentar_texto':True, 'favoritar_texto': True, 'favoritar_assunto':True, 'favoritar_pasta':True, 'favoritar_autor': True, 'editar_perfil_self': True, 'ver_perfil_self': True}

class Autor(AbstractUserRole):
	available_permissions = {'comentar_texto':True, 'favoritar_texto': True, 'favoritar_assunto':True, 'favoritar_pasta':True, 'favoritar_autor': True, 'editar_perfil_self': True, 'ver_perfil_self':True, 'cadastrar_texto': True, 'editar_texto':True, 'deletar_texto':True, 'publicar_texto': True, 'ver_avaliacao': True}

class Professor(AbstractUserRole):
	available_permissions = {'comentar_texto':True, 'favoritar_texto': True, 'favoritar_assunto':True, 'favoritar_pasta':True, 'favoritar_autor': True, 'editar_perfil_self': True, 'ver_perfil_self':True, 'cadastrar_texto': True, 'editar_texto':True, 'deletar_texto':True, 'publicar_texto': True, 'ver_avaliacao': True, 'cadastrar_assunto': True, 'editar_assunto':True,'deletar_assunto':True, 'cadastrar_pasta': True, 'editar_pasta':True, 'deletar_pasta':True, 'editar_perfil':True, 'deletar_perfil':True, 'avaliar_texto': True}