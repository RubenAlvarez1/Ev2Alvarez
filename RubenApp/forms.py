from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from .models import Autor, Editorial, Categoria, Libro
from datetime import date


class DateInputWidget(forms.DateInput):
    """Widget personalizado para fechas"""
    
    def __init__(self, attrs=None):
        default_attrs = {'type': 'date', 'class': 'form-control'}
        if attrs:
            default_attrs.update(attrs)
        super().__init__(attrs=default_attrs, format='%Y-%m-%d')
    
    def format_value(self, value):
        """Asegura que el valor se formatee correctamente para HTML input type=date"""
        if value is None:
            return ''
        
        if isinstance(value, str):
            if '/' in value:
                try:
                    parts = value.split('/')
                    if len(parts) == 3:
                        return f"{parts[2]}-{parts[1].zfill(2)}-{parts[0].zfill(2)}"
                except:
                    pass
            return value
        
        try:
            return value.strftime('%Y-%m-%d')
        except AttributeError:
            return ''


class CustomUserCreationForm(UserCreationForm):
    """Formulario personalizado para registro de usuarios"""
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'})
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'})
    )
    
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de usuario'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Contraseña'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirmar contraseña'})
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user


class UserProfileForm(forms.ModelForm):
    """Formulario para editar perfil de usuario"""
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }


class LibroForm(forms.ModelForm):
    """Formulario para crear y editar libros"""
    
    class Meta:
        model = Libro
        fields = [
            'isbn', 'titulo', 'autor', 'editorial', 'categoria',
            'año_publicacion', 'num_paginas', 'idioma', 'descripcion',
            'portada'
        ]
        widgets = {
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del libro'}),
            'autor': forms.Select(attrs={'class': 'form-control'}),
            'editorial': forms.Select(attrs={'class': 'form-control'}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'año_publicacion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1000, 'max': 2025}),
            'num_paginas': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'idioma': forms.Select(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descripción del libro'}),
            'portada': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }


class AutorForm(forms.ModelForm):
    """Formulario para crear y editar autores"""
    
    class Meta:
        model = Autor
        fields = ['nombre', 'apellido', 'nacionalidad', 'fecha_nacimiento', 'biografia']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'nacionalidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nacionalidad'}),
            'fecha_nacimiento': DateInputWidget(),
            'biografia': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Biografía (opcional)'}),
        }


class EditorialForm(forms.ModelForm):
    """Formulario para crear y editar editoriales"""
    
    class Meta:
        model = Editorial
        fields = ['nombre', 'pais', 'año_fundacion', 'direccion', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la editorial'}),
            'pais': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'País'}),
            'año_fundacion': forms.NumberInput(attrs={'class': 'form-control', 'min': 1800, 'max': 2025}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección (opcional)'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono (opcional)'}),
        }


class CategoriaForm(forms.ModelForm):
    """Formulario para crear y editar categorías"""
    
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la categoría'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción (opcional)'}),
        }


class FiltroLibrosForm(forms.Form):
    """Formulario para filtros de búsqueda de libros"""
    titulo = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar por título...'
        })
    )
    
    autor = forms.ModelChoiceField(
        queryset=Autor.objects.all(),
        required=False,
        empty_label="Todos los autores",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        required=False,
        empty_label="Todas las categorías",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    editorial = forms.ModelChoiceField(
        queryset=Editorial.objects.all(),
        required=False,
        empty_label="Todas las editoriales",
        widget=forms.Select(attrs={'class': 'form-control'})
    )