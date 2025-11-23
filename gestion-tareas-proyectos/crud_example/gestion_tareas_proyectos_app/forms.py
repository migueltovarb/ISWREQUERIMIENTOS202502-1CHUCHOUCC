from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import Usuario, Tarea, Comentario, Proyecto, Grupo, ArchivoAdjunto



# -------------------------
#   FORMULARIO DE REGISTRO DE USUARIO
# -------------------------
class RegistroUsuarioForm(UserCreationForm):
    """Formulario para crear nuevos usuarios"""
    
    class Meta:
        model = Usuario
        fields = ['first_name', 'username', 'email', 'rol', 'password1', 'password2']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Usuario'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'rol': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'first_name': 'Nombre completo',
            'username': 'Usuario',
            'email': 'Correo electrónico',
            'rol': 'Rol en el sistema',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Agregar clases de Bootstrap a los campos de contraseña
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Contraseña'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirmar contraseña'})
        self.fields['password1'].label = 'Contraseña'
        self.fields['password2'].label = 'Confirmar contraseña'


# ... resto del código permanece igual ...


# -------------------------
#   FORMULARIO DE EDICIÓN DE USUARIO
# -------------------------
class EditarUsuarioForm(UserChangeForm):
    """Formulario para editar usuarios existentes"""
    
    class Meta:
        model = Usuario
        fields = ['username', 'first_name', 'last_name', 'email', 'rol']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'rol': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remover el campo de contraseña del formulario de edición
        if 'password' in self.fields:
            del self.fields['password']


# -------------------------
#   FORMULARIO DE PROYECTO
# -------------------------
class ProyectoForm(forms.ModelForm):
    """Formulario para crear y editar proyectos"""
    
    class Meta:
        model = Proyecto
        fields = ['titulo', 'grupo']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título del proyecto'
            }),
            'grupo': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
        labels = {
            'titulo': 'Título del Proyecto',
            'grupo': 'Grupo asignado',
        }


# -------------------------
#   FORMULARIO DE GRUPO
# -------------------------
class GrupoForm(forms.ModelForm):
    """Formulario para crear y editar grupos"""
    
    class Meta:
        model = Grupo
        fields = ['nombre_grupo', 'miembros']
        widgets = {
            'nombre_grupo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del grupo'
            }),
            'miembros': forms.SelectMultiple(attrs={
                'class': 'form-control',
                'size': '5'
            }),
        }
        labels = {
            'nombre_grupo': 'Nombre del Grupo',
            'miembros': 'Miembros',
        }


# -------------------------
#   FORMULARIO DE TAREA
# -------------------------
class TareaForm(forms.ModelForm):
    """Formulario para crear y editar tareas"""
    
    class Meta:
        model = Tarea
        fields = ['proyecto', 'titulo', 'descripcion', 'responsable', 
                  'fecha_vencimiento', 'estado', 'prioridad']
        widgets = {
            'proyecto': forms.Select(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la tarea'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Descripción detallada de la tarea'
            }),
            'responsable': forms.Select(attrs={'class': 'form-control'}),
            'fecha_vencimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'prioridad': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'proyecto': 'Proyecto',
            'titulo': 'Título',
            'descripcion': 'Descripción',
            'responsable': 'Responsable',
            'fecha_vencimiento': 'Fecha de vencimiento',
            'estado': 'Estado',
            'prioridad': 'Prioridad',
        }


# -------------------------
#   FORMULARIO DE COMENTARIO
# -------------------------
class ComentarioForm(forms.ModelForm):
    """Formulario para agregar comentarios a tareas"""
    
    FORMATO_CHOICES = [
        ('normal', 'Normal'),
        ('negrita', 'Negrita'),
        ('cursiva', 'Cursiva'),
        ('encabezado', 'Encabezado'),
    ]
    
    formato = forms.ChoiceField(
        choices=FORMATO_CHOICES,
        required=False,
        initial='normal',
        widget=forms.Select(attrs={'class': 'format-select'})
    )
    
    class Meta:
        model = Comentario
        fields = ['contenido', 'formato']
        widgets = {
            'contenido': forms.Textarea(attrs={
                'class': 'comment-input',
                'rows': 3,
                'placeholder': 'Escribe tu comentario aquí...'
            }),
        }
        labels = {
            'contenido': '',
            'formato': 'Formato',
        }



# -------------------------
#   FORMULARIO DE ARCHIVO ADJUNTO
# -------------------------
class ArchivoAdjuntoForm(forms.ModelForm):
    """Formulario para adjuntar archivos a tareas"""
    
    class Meta:
        model = ArchivoAdjunto
        fields = ['archivo']
        widgets = {
            'archivo': forms.FileInput(attrs={
                'class': 'file-input',
                'accept': '.pdf,.doc,.docx,.xls,.xlsx,.jpg,.jpeg,.png'
            }),
        }
        labels = {
            'archivo': 'Seleccionar archivo',
        }
    
    def clean_archivo(self):
        archivo = self.cleaned_data.get('archivo')
        if archivo:
            # Validar tamaño (máximo 50MB)
            if archivo.size > 50 * 1024 * 1024:
                raise forms.ValidationError('El archivo no puede superar los 50 MB.')
            
            # Validar extensión
            extension = archivo.name.split('.')[-1].lower()
            extensiones_permitidas = ['pdf', 'doc', 'docx', 'xls', 'xlsx', 'jpg', 'jpeg', 'png']
            if extension not in extensiones_permitidas:
                raise forms.ValidationError(
                    f'Formato de archivo no permitido. Use: {", ".join(extensiones_permitidas)}'
                )
        return archivo