from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from a.models.usuario import Usuario
from rolepermissions.roles import assign_role
from rolepermissions.decorators import has_role_decorator, has_permission_decorator
from rolepermissions.roles import assign_role
from django.contrib.auth.models import User

def ler_