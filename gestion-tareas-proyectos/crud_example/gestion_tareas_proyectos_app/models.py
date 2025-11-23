from django.db import models
from django.contrib.auth.models import AbstractUser


# -------------------------
#   USUARIO BASE
# -------------------------
class Usuario(AbstractUser):
    ROLES = (
        ('empleado', 'Empleado'),
        ('lider', 'Líder'),
        ('administrador', 'Administrador'),
        ('gerencia', 'Gerencia'),
    )

    rol = models.CharField(max_length=20, choices=ROLES, default='empleado')
    
    # Evitar conflictos con auth.User
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='usuario_set',  # ← Cambiado
        related_query_name='usuario',
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='usuario_set',  # ← Cambiado
        related_query_name='usuario',
    )

    def __str__(self):
        return f"{self.username} ({self.rol})"


# -------------------------
#   EMPLEADO
# -------------------------
class Empleado(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    tareas_pendientes = models.IntegerField(default=0)
    tareas_completadas = models.IntegerField(default=0)

    def __str__(self):
        return f"Empleado: {self.usuario.username}"


# -------------------------
#   LIDER
# -------------------------
class Lider(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    grupos_creados = models.IntegerField(default=0)

    def __str__(self):
        return f"Lider: {self.usuario.username}"


# -------------------------
#   ADMINISTRADOR
# -------------------------
class Administrador(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)

    def __str__(self):
        return f"Administrador: {self.usuario.username}"


# -------------------------
#   GERENCIA
# -------------------------
class Gerencia(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    reportes_generados = models.IntegerField(default=0)

    def __str__(self):
        return f"Gerencia: {self.usuario.username}"


# -------------------------
#   GRUPO
# -------------------------
class Grupo(models.Model):
    nombre_grupo = models.CharField(max_length=100)
    miembros = models.ManyToManyField(Usuario, related_name="grupos_proyecto")  # ← Cambiado para evitar confusión

    def __str__(self):
        return self.nombre_grupo


# -------------------------
#   PROYECTO
# -------------------------
class Proyecto(models.Model):
    titulo = models.CharField(max_length=200)
    grupo = models.ForeignKey(Grupo, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.titulo


# -------------------------
#   TAREA
# -------------------------
class Tarea(models.Model):
    ESTADO = (
        ('pendiente', 'Pendiente'),
        ('proceso', 'En progreso'),
        ('completada', 'Completada'),
    )

    PRIORIDAD = (
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta'),
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    responsable = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)
    fecha_vencimiento = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADO, default='pendiente')
    prioridad = models.CharField(max_length=20, choices=PRIORIDAD, default='media')

    def __str__(self):
        return self.titulo


# -------------------------
#   COMENTARIO
# -------------------------
class Comentario(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='comentarios')
    contenido = models.TextField(max_length=1000)
    fecha_comentario = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_comentario']

    def __str__(self):
        return f"Comentario de {self.usuario.username}"
    
    # -------------------------
#   ARCHIVO ADJUNTO 
# -------------------------
class ArchivoAdjunto(models.Model):
    tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='archivos')
    archivo = models.FileField(upload_to='archivos_tareas/')
    nombre_original = models.CharField(max_length=255)
    fecha_subida = models.DateTimeField(auto_now_add=True)
    subido_por = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.nombre_original} - {self.tarea.titulo}"