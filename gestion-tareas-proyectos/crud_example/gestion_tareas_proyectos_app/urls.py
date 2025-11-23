from django.urls import path
from . import views

urlpatterns = [
    # Autenticación
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro_view, name='registro'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Proyectos
    path('proyectos/', views.proyectos_list, name='proyectos_list'),
    path('proyectos/crear/', views.proyecto_create, name='proyecto_create'),
    path('proyectos/<int:pk>/', views.proyecto_detail, name='proyecto_detail'),
    path('proyectos/<int:pk>/editar/', views.proyecto_update, name='proyecto_update'),
    path('proyectos/<int:pk>/eliminar/', views.proyecto_delete, name='proyecto_delete'),
    
    # Tareas
    path('tareas/', views.tareas_list, name='tareas_list'),
    path('tareas/crear/', views.tarea_create, name='tarea_create'),
    path('tareas/<int:pk>/', views.tarea_detail, name='tarea_detail'),
    path('tareas/<int:pk>/editar/', views.tarea_update, name='tarea_update'),
    path('tareas/<int:pk>/eliminar/', views.tarea_delete, name='tarea_delete'),
     path('tareas/<int:pk>/completar/', views.tarea_completar, name='tarea_completar'),
    path('tareas/<int:pk>/estado/<str:nuevo_estado>/', views.tarea_cambiar_estado, name='tarea_cambiar_estado'),
    
    # Grupos (ASEGÚRATE DE QUE ESTAS LÍNEAS ESTÉN PRESENTES)
    path('grupos/', views.grupos_list, name='grupos_list'),
    path('grupos/crear/', views.grupo_create, name='grupo_create'),
    path('grupos/<int:pk>/editar/', views.grupo_update, name='grupo_update'),
    path('grupos/<int:pk>/eliminar/', views.grupo_delete, name='grupo_delete'),
    
    # Usuarios
    path('usuarios/', views.usuarios_list, name='usuarios_list'),
    path('usuarios/<int:pk>/', views.usuario_detail, name='usuario_detail'),
    
    # Reportes
    path('reportes/', views.reportes, name='reportes'),
    path('archivos/<int:pk>/descargar/', views.descargar_archivo, name='descargar_archivo'),
    path('archivos/<int:pk>/eliminar/', views.eliminar_archivo, name='eliminar_archivo'),
]