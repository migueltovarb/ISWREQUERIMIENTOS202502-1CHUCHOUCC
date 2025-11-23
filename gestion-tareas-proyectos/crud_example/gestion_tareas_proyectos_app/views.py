from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.db.models import Q, Count
from django.http import FileResponse, Http404
import os  

from .models import (Usuario, Tarea, Proyecto, Grupo, Comentario, 
                     Empleado, Lider, Administrador, Gerencia, ArchivoAdjunto)
from .forms import (RegistroUsuarioForm, EditarUsuarioForm, TareaForm, 
                    ComentarioForm, ProyectoForm, GrupoForm, ArchivoAdjuntoForm)

# -------------------------
#   AUTENTICACIÓN
# -------------------------
def login_view(request):
    """Vista de login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    
    return render(request, 'login.html')


def logout_view(request):
    """Vista de logout"""
    logout(request)
    messages.success(request, 'Sesión cerrada exitosamente')
    return redirect('login')


def registro_view(request):
    """Vista de registro de usuarios"""
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            
            # Crear el perfil correspondiente según el rol
            rol = usuario.rol
            if rol == 'empleado':
                Empleado.objects.create(usuario=usuario)
            elif rol == 'lider':
                Lider.objects.create(usuario=usuario)
            elif rol == 'administrador':
                Administrador.objects.create(usuario=usuario)
            elif rol == 'gerencia':
                Gerencia.objects.create(usuario=usuario)
            
            messages.success(request, 'Usuario registrado exitosamente')
            return redirect('login')
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'registro.html', {'form': form})

# -------------------------
#   DASHBOARD
# -------------------------
@login_required
def dashboard(request):
    """Vista principal del dashboard"""
    usuario = request.user
    
    # Estadísticas generales
    total_proyectos = Proyecto.objects.count()
    tareas_pendientes = Tarea.objects.filter(estado='pendiente').count()
    tareas_en_progreso = Tarea.objects.filter(estado='proceso').count()
    
    # Tareas asignadas al usuario actual
    tareas_asignadas = Tarea.objects.filter(responsable=usuario).count()
    
    # Últimas tareas
    tareas = Tarea.objects.all().order_by('-fecha_vencimiento')[:10]
    
    context = {
        'total_proyectos': total_proyectos,
        'tareas_pendientes': tareas_pendientes,
        'tareas_en_progreso': tareas_en_progreso,
        'tareas_asignadas': tareas_asignadas,
        'tareas': tareas,
    }
    
    return render(request, 'dashboard.html', context)


# -------------------------
#   PROYECTOS
# -------------------------
@login_required
def proyectos_list(request):
    """Lista de proyectos"""
    query = request.GET.get('q', '')
    
    if query:
        proyectos = Proyecto.objects.filter(
            Q(titulo__icontains=query) | Q(grupo__nombre_grupo__icontains=query)
        )
    else:
        proyectos = Proyecto.objects.all()
    
    context = {
        'proyectos': proyectos,
        'query': query,
    }
    
    return render(request, 'proyectos/list.html', context)


@login_required
def proyecto_create(request):
    """Crear proyecto"""
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proyecto creado exitosamente')
            return redirect('proyectos_list')
    else:
        form = ProyectoForm()
    
    return render(request, 'proyectos/form.html', {'form': form, 'titulo': 'Crear Proyecto'})


@login_required
def proyecto_update(request, pk):
    """Editar proyecto"""
    proyecto = get_object_or_404(Proyecto, pk=pk)
    
    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proyecto actualizado exitosamente')
            return redirect('proyectos_list')
    else:
        form = ProyectoForm(instance=proyecto)
    
    return render(request, 'proyectos/form.html', {'form': form, 'titulo': 'Editar Proyecto'})


@login_required
def proyecto_delete(request, pk):
    """Eliminar proyecto"""
    proyecto = get_object_or_404(Proyecto, pk=pk)
    
    if request.method == 'POST':
        proyecto.delete()
        messages.success(request, 'Proyecto eliminado exitosamente')
        return redirect('proyectos_list')
    
    return render(request, 'proyectos/delete.html', {'proyecto': proyecto})


@login_required
def proyecto_detail(request, pk):
    """Detalle del proyecto"""
    proyecto = get_object_or_404(Proyecto, pk=pk)
    tareas = Tarea.objects.filter(proyecto=proyecto)
    
    context = {
        'proyecto': proyecto,
        'tareas': tareas,
    }
    
    return render(request, 'proyectos/detail.html', context)


# -------------------------
#   TAREAS
# -------------------------
@login_required
def tareas_list(request):
    """Lista de tareas"""
    query = request.GET.get('q', '')
    estado_filter = request.GET.get('estado', '')
    prioridad_filter = request.GET.get('prioridad', '')
    
    tareas = Tarea.objects.all()
    
    if query:
        tareas = tareas.filter(
            Q(titulo__icontains=query) | Q(descripcion__icontains=query)
        )
    
    if estado_filter:
        tareas = tareas.filter(estado=estado_filter)
    
    if prioridad_filter:
        tareas = tareas.filter(prioridad=prioridad_filter)
    
    tareas = tareas.order_by('-fecha_vencimiento')
    
    context = {
        'tareas': tareas,
        'query': query,
        'estado_filter': estado_filter,
        'prioridad_filter': prioridad_filter,
    }
    
    return render(request, 'tareas/list.html', context)


@login_required
def tarea_create(request):
    """Crear tarea"""
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea creada exitosamente')
            return redirect('tareas_list')
    else:
        form = TareaForm()
    
    return render(request, 'tareas/form.html', {'form': form, 'titulo': 'Crear Tarea'})


@login_required
def tarea_update(request, pk):
    """Editar tarea"""
    tarea = get_object_or_404(Tarea, pk=pk)
    
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada exitosamente')
            return redirect('tareas_list')
    else:
        form = TareaForm(instance=tarea)
    
    return render(request, 'tareas/form.html', {'form': form, 'titulo': 'Editar Tarea'})


@login_required
def tarea_delete(request, pk):
    """Eliminar tarea"""
    tarea = get_object_or_404(Tarea, pk=pk)
    
    if request.method == 'POST':
        tarea.delete()
        messages.success(request, 'Tarea eliminada exitosamente')
        return redirect('tareas_list')
    
    return render(request, 'tareas/delete.html', {'tarea': tarea})



@login_required
def tarea_detail(request, pk):
    """Detalle de la tarea con comentarios y archivos"""
    tarea = get_object_or_404(Tarea, pk=pk)
    comentarios = Comentario.objects.filter(tarea=tarea).order_by('-fecha_comentario')
    archivos = ArchivoAdjunto.objects.filter(tarea=tarea).order_by('-fecha_subida')
    
    comentario_form = ComentarioForm()
    archivo_form = ArchivoAdjuntoForm()
    
    if request.method == 'POST':
        # Manejar comentario
        if 'comentario_submit' in request.POST:
            comentario_form = ComentarioForm(request.POST)
            if comentario_form.is_valid():
                comentario = comentario_form.save(commit=False)
                comentario.usuario = request.user
                comentario.tarea = tarea
                comentario.save()
                messages.success(request, 'Comentario agregado exitosamente')
                return redirect('tarea_detail', pk=pk)
        
        # Manejar archivo adjunto
        elif 'archivo_submit' in request.POST:
            archivo_form = ArchivoAdjuntoForm(request.POST, request.FILES)
            if archivo_form.is_valid():
                archivo = archivo_form.save(commit=False)
                archivo.tarea = tarea
                archivo.subido_por = request.user
                archivo.nombre_original = request.FILES['archivo'].name
                archivo.save()
                messages.success(request, 'Archivo adjuntado exitosamente')
                return redirect('tarea_detail', pk=pk)
    
    context = {
        'tarea': tarea,
        'comentarios': comentarios,
        'archivos': archivos,
        'comentario_form': comentario_form,
        'archivo_form': archivo_form,
    }
    
    return render(request, 'tareas/detail.html', context)


# -------------------------
#   GRUPOS
# -------------------------
@login_required
def grupos_list(request):
    """Lista de grupos"""
    grupos = Grupo.objects.all()
    return render(request, 'grupos/list.html', {'grupos': grupos})


@login_required
def grupo_create(request):
    """Crear grupo"""
    if request.method == 'POST':
        form = GrupoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grupo creado exitosamente')
            return redirect('grupos_list')
    else:
        form = GrupoForm()
    
    return render(request, 'grupos/form.html', {'form': form, 'titulo': 'Crear Grupo'})


@login_required
def grupo_update(request, pk):
    """Editar grupo"""
    grupo = get_object_or_404(Grupo, pk=pk)
    
    if request.method == 'POST':
        form = GrupoForm(request.POST, instance=grupo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grupo actualizado exitosamente')
            return redirect('grupos_list')
    else:
        form = GrupoForm(instance=grupo)
    
    return render(request, 'grupos/form.html', {'form': form, 'titulo': 'Editar Grupo'})


@login_required
def grupo_delete(request, pk):
    """Eliminar grupo"""
    grupo = get_object_or_404(Grupo, pk=pk)
    
    if request.method == 'POST':
        grupo.delete()
        messages.success(request, 'Grupo eliminado exitosamente')
        return redirect('grupos_list')
    
    return render(request, 'grupos/delete.html', {'grupo': grupo})


# -------------------------
#   USUARIOS
# -------------------------
@login_required
def usuarios_list(request):
    """Lista de usuarios"""
    usuarios = Usuario.objects.all()
    return render(request, 'usuarios/list.html', {'usuarios': usuarios})


@login_required
def usuario_detail(request, pk):
    """Detalle del usuario"""
    usuario = get_object_or_404(Usuario, pk=pk)
    tareas = Tarea.objects.filter(responsable=usuario)
    
    context = {
        'usuario': usuario,
        'tareas': tareas,
    }
    
    return render(request, 'usuarios/detail.html', context)


# -------------------------
#   REPORTES
# -------------------------
@login_required
def reportes(request):
    """Vista de reportes y estadísticas"""
    # Estadísticas generales
    total_usuarios = Usuario.objects.count()
    total_proyectos = Proyecto.objects.count()
    total_tareas = Tarea.objects.count()
    total_grupos = Grupo.objects.count()
    
    # Tareas por estado (querysets para iterar en el template)
    tareas_por_estado = {
        'pendiente': Tarea.objects.filter(estado='pendiente').order_by('-fecha_vencimiento'),
        'proceso': Tarea.objects.filter(estado='proceso').order_by('-fecha_vencimiento'),
        'completada': Tarea.objects.filter(estado='completada').order_by('-fecha_vencimiento'),
    }
    
    # Conteos de tareas por estado (para gráficos/números)
    tareas_estado_counts = {
        'pendiente': Tarea.objects.filter(estado='pendiente').count(),
        'proceso': Tarea.objects.filter(estado='proceso').count(),
        'completada': Tarea.objects.filter(estado='completada').count(),
    }
    
    # Tareas por prioridad (números)
    tareas_por_prioridad = {
        'baja': Tarea.objects.filter(prioridad='baja').count(),
        'media': Tarea.objects.filter(prioridad='media').count(),
        'alta': Tarea.objects.filter(prioridad='alta').count(),
    }
    
    # Listas de tareas para mostrar
    tareas_completadas = Tarea.objects.filter(estado='completada').order_by('-fecha_vencimiento')[:5]
    tareas_pendientes = Tarea.objects.filter(estado='pendiente').order_by('-fecha_vencimiento')[:5]
    
    # Usuarios más activos (con más tareas)
    usuarios_activos = Usuario.objects.annotate(
        num_tareas=Count('tarea')
    ).order_by('-num_tareas')[:5]
    
    context = {
        'total_usuarios': total_usuarios,
        'total_proyectos': total_proyectos,
        'total_tareas': total_tareas,
        'total_grupos': total_grupos,
        'tareas_por_estado': tareas_por_estado,  # ← Querysets (iterable)
        'tareas_estado_counts': tareas_estado_counts,  # ← Counts (for display)
        'tareas_por_prioridad': tareas_por_prioridad,
        'tareas_completadas': tareas_completadas,
        'tareas_pendientes': tareas_pendientes,
        'usuarios_activos': usuarios_activos,
    }
    
    return render(request, 'reportes.html', context)

@login_required
def descargar_archivo(request, pk):
    """Descargar archivo adjunto"""
    archivo = get_object_or_404(ArchivoAdjunto, pk=pk)
    
    if not os.path.exists(archivo.archivo.path):
        raise Http404("El archivo no existe")
    
    response = FileResponse(open(archivo.archivo.path, 'rb'))
    response['Content-Disposition'] = f'attachment; filename="{archivo.nombre_original}"'
    return response


@login_required
def eliminar_archivo(request, pk):
    """Eliminar archivo adjunto"""
    archivo = get_object_or_404(ArchivoAdjunto, pk=pk)
    tarea_id = archivo.tarea.id
    
    if request.method == 'POST':
        # Eliminar el archivo físico
        if os.path.exists(archivo.archivo.path):
            os.remove(archivo.archivo.path)
        
        archivo.delete()
        messages.success(request, 'Archivo eliminado exitosamente')
        return redirect('tarea_detail', pk=tarea_id)
    
    return redirect('tarea_detail', pk=tarea_id)

@login_required
def tarea_completar(request, pk):
    """Marcar tarea como completada"""
    tarea = get_object_or_404(Tarea, pk=pk)
    
    if request.method == 'POST':
        tarea.estado = 'completada'
        tarea.save()
        messages.success(request, f'La tarea "{tarea.titulo}" ha sido marcada como completada')
        return redirect('tarea_detail', pk=pk)
    
    return redirect('tarea_detail', pk=pk)


@login_required
def tarea_cambiar_estado(request, pk, nuevo_estado):
    """Cambiar el estado de una tarea"""
    tarea = get_object_or_404(Tarea, pk=pk)
    
    estados_validos = ['pendiente', 'proceso', 'completada']
    
    if nuevo_estado in estados_validos:
        tarea.estado = nuevo_estado
        tarea.save()
        messages.success(request, f'Estado actualizado a "{tarea.get_estado_display()}"')
    else:
        messages.error(request, 'Estado no válido')
    
    return redirect('tarea_detail', pk=pk)