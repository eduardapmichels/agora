"""agora URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views


urlpatterns = [
    path('', views.index, name = 'index'),
    path('admin/', admin.site.urls),
    path('a/', include('a.urls')),
    #Visualização pública
    path('assunto_geral/', views.assuntos_pasta_list, name = 'assuntos_pasta_list'),
    path('assunto_geral/<int:pasta_id>/', views.pasta_texto_list, name = 'pasta_texto_list'),
    #path('assunto_geral/<int:pasta_id>/texto', views.texto_list, name = 'texto_list'),
    #path('assunto_geral/<int:pasta_id>/texto/<int:texto_id>', views.texto_read, name = 'texto_read')
]
