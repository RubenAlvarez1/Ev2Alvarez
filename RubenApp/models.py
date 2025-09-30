from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from datetime import date


class Autor(models.Model):
    """Modelo para almacenar información de autores"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    nacionalidad = models.CharField(max_length=50, verbose_name="Nacionalidad")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento", null=True, blank=True)
    biografia = models.TextField(verbose_name="Biografía", blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        db_table = 'ruben_autor'
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ['apellido', 'nombre']

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    def get_nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

    def get_edad(self):
        if self.fecha_nacimiento:
            today = date.today()
            return today.year - self.fecha_nacimiento.year - ((today.month, today.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day))
        return None


class Editorial(models.Model):
    """Modelo para almacenar información de editoriales"""
    nombre = models.CharField(max_length=150, unique=True, verbose_name="Nombre")
    pais = models.CharField(max_length=50, verbose_name="País")
    año_fundacion = models.IntegerField(
        verbose_name="Año de Fundación",
        validators=[MinValueValidator(1800), MaxValueValidator(2025)]
    )
    direccion = models.CharField(max_length=200, verbose_name="Dirección", blank=True)
    telefono = models.CharField(
        max_length=15,
        verbose_name="Teléfono",
        blank=True,
        validators=[RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Número de teléfono debe estar en formato internacional")]
    )
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        db_table = 'ruben_editorial'
        verbose_name = "Editorial"
        verbose_name_plural = "Editoriales"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    """Modelo para categorías de libros"""
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre")
    descripcion = models.TextField(verbose_name="Descripción", blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        db_table = 'ruben_categoria'
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    def get_total_libros(self):
        return self.libro_set.count()


class Libro(models.Model):
    """Modelo principal para libros de la biblioteca"""
    IDIOMAS_CHOICES = [
        ('es', 'Español'),
        ('en', 'Inglés'),
        ('fr', 'Francés'),
        ('de', 'Alemán'),
        ('it', 'Italiano'),
        ('pt', 'Portugués'),
        ('otro', 'Otro'),
    ]

    isbn = models.CharField(
        max_length=13,
        unique=True,
        primary_key=True,
        verbose_name="ISBN",
        validators=[RegexValidator(regex=r'^[\d\-]{10,13}$', message="ISBN debe tener formato válido")]
    )
    titulo = models.CharField(max_length=200, verbose_name="Título")
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, verbose_name="Autor")
    editorial = models.ForeignKey(Editorial, on_delete=models.CASCADE, verbose_name="Editorial")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, verbose_name="Categoría")
    año_publicacion = models.IntegerField(
        verbose_name="Año de Publicación",
        validators=[MinValueValidator(1000), MaxValueValidator(2025)]
    )
    num_paginas = models.PositiveIntegerField(verbose_name="Número de Páginas")
    idioma = models.CharField(max_length=5, choices=IDIOMAS_CHOICES, default='es', verbose_name="Idioma")
    archivo_pdf = models.FileField(upload_to='documentos/', blank=True, verbose_name="Archivo PDF")
    portada = models.ImageField(upload_to='portadas/', blank=True, verbose_name="Portada")
    descripcion = models.TextField(verbose_name="Descripción", blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        db_table = 'ruben_libro'
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ['titulo']

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    def get_portada_url(self):
        if self.portada:
            return self.portada.url
        return '/static/img/default-book.jpg'