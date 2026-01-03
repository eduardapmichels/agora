from rolepermissions.roles import AbstractUserRole


#visitante:ver index, ver página sobre, buscar texto, ver lista de autores e seus textos, ver assuntos gerais, ver pastas tematicas, exportar texto em pdf, ler comentários, fazer cadastro (exclude/include) fazer login
#usuario: adicionar e deletar seus comentários de um texto, atualizar perfil, deletar perfil, fazer logout, se tornar um autor, adicionar e remover texto dos favoritos, adicionar e remover autor dos favoritos
#autor: criar texto, editar texto, deletar texto, deletar comentários de outros usuários de seu texto, visualizar avaliação, privar ou publicar texto, se tornar um professor, visualizar próprios textos.
#professor: criar assunto geral, atualizar assunto geral, deletar assunto geral,criar pasta temática, atualizar pasta temática, deletar pasta temática, criar curso, deletar curso, atualizar curso, visualizar cursos
#professor: criar assunto geral, atualizar assunto geral, deletar assunto geral,criar pasta temática, atualizar pasta temática, deletar pasta temática, criar curso, deletar curso, atualizar curso, visualizar cursos, visualizar lista de usuários, deletar usuário diferente de si, mudar papel de usuários, adicionar e remover avaliação, adicionar e remover comentários, remover comentários de outros usuários, editar textos de outros usuários, deletar textos de outros usuários, publicar e privar textos de outros usuários.
class Usuario(AbstractUserRole):
	available_permissions = {}

class Autor(AbstractUserRole):
	available_permissions = {}

class Professor(AbstractUserRole):
	available_permissions = {}