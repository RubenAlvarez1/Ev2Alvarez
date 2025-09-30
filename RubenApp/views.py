from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import HttpResponse, JsonResponse
from django.urls import reverse
from django.conf import settings
import openpyxl
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch
from datetime import datetime
import os

from .models import Libro, Autor, Editorial, Categoria
from .forms import (
    CustomUserCreationForm, UserProfileForm, LibroForm, AutorForm,
    EditorialForm, CategoriaForm, FiltroLibrosForm
)


def is_admin(user):
    """Función para verificar si el usuario es administrador"""
    return user.is_staff or user.is_superuser


# =============================================================================
# VISTAS PRINCIPALES
# =============================================================================

def index(request):
    """Vista principal del sistema"""
    context = {
        'total_libros': Libro.objects.count(),
        'total_autores': Autor.objects.count(),
        'total_editoriales': Editorial.objects.count(),
        'total_categorias': Categoria.objects.count(),
    }
    return render(request, 'index.html', context)


# =============================================================================
# AUTENTICACIÓN
# =============================================================================

def register_view(request):
    """Vista para registro de usuarios"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Cuenta creada exitosamente para {username}!')
            login(request, user)
            return redirect('index')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{form.fields[field].label}: {error}')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})


@login_required
def profile_view(request):
    """Vista para ver perfil del usuario"""
    return render(request, 'registration/profile.html', {'user': request.user})


@login_required
def edit_profile(request):
    """Vista para editar perfil del usuario"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil actualizado exitosamente.')
            return redirect('profile')
        else:
            messages.error(request, 'Por favor, corrige los errores.')
    else:
        form = UserProfileForm(instance=request.user)
    
    return render(request, 'registration/edit_profile.html', {'form': form})


@login_required
def change_password(request):
    """Vista para cambiar contraseña"""
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Mantener la sesión activa
            messages.success(request, 'Contraseña cambiada exitosamente.')
            return redirect('profile')
        else:
            messages.error(request, 'Por favor, corrige los errores.')
    else:
        form = PasswordChangeForm(request.user)
    
    return render(request, 'registration/change_password.html', {'form': form})


# =============================================================================
# CATÁLOGO DE LIBROS (Solo usuarios autenticados)
# =============================================================================

@login_required
def catalogo_libros(request):
    """Vista del catálogo de libros con filtros - Requiere autenticación"""
    libros = Libro.objects.select_related('autor', 'editorial', 'categoria').all()
    form = FiltroLibrosForm(request.GET)
    
    # Aplicar filtros
    if form.is_valid():
        if form.cleaned_data.get('titulo'):
            titulo = form.cleaned_data['titulo']
            libros = libros.filter(
                Q(titulo__icontains=titulo) |
                Q(isbn__icontains=titulo) |
                Q(autor__nombre__icontains=titulo) |
                Q(autor__apellido__icontains=titulo)
            )
        
        if form.cleaned_data.get('autor'):
            libros = libros.filter(autor=form.cleaned_data['autor'])
        
        if form.cleaned_data.get('categoria'):
            libros = libros.filter(categoria=form.cleaned_data['categoria'])
        
        if form.cleaned_data.get('editorial'):
            libros = libros.filter(editorial=form.cleaned_data['editorial'])
    
    # Paginación
    paginator = Paginator(libros, 12)
    page_number = request.GET.get('page')
    libros_paginados = paginator.get_page(page_number)
    
    return render(request, 'catalogo/libros.html', {
        'libros': libros_paginados,
        'form': form,
        'total_libros': libros.count()
    })


# =============================================================================
# ADMINISTRACIÓN DE LIBROS (Solo administradores)
# =============================================================================

@login_required
@user_passes_test(is_admin)
def lista_libros_admin(request):
    """Vista administrativa de libros"""
    libros = Libro.objects.select_related('autor', 'editorial', 'categoria').all()
    form = FiltroLibrosForm(request.GET)
    
    # Aplicar filtros
    if form.is_valid():
        if form.cleaned_data.get('titulo'):
            titulo = form.cleaned_data['titulo']
            libros = libros.filter(
                Q(titulo__icontains=titulo) |
                Q(isbn__icontains=titulo) |
                Q(autor__nombre__icontains=titulo) |
                Q(autor__apellido__icontains=titulo)
            )
        
        if form.cleaned_data.get('autor'):
            libros = libros.filter(autor=form.cleaned_data['autor'])
        
        if form.cleaned_data.get('categoria'):
            libros = libros.filter(categoria=form.cleaned_data['categoria'])
        
        if form.cleaned_data.get('editorial'):
            libros = libros.filter(editorial=form.cleaned_data['editorial'])
    
    # Paginación
    paginator = Paginator(libros, 15)
    page_number = request.GET.get('page')
    libros_paginados = paginator.get_page(page_number)
    
    return render(request, 'admin/libros_admin.html', {
        'libros': libros_paginados,
        'form': form,
        'total_libros': libros.count()
    })


@login_required
@user_passes_test(is_admin)
def crear_libro(request):
    """Vista para crear un nuevo libro"""
    if request.method == 'POST':
        form = LibroForm(request.POST, request.FILES)
        if form.is_valid():
            libro = form.save()
            messages.success(request, f'Libro "{libro.titulo}" creado exitosamente.')
            return redirect('catalogo_libros')
        else:
            messages.error(request, 'Por favor, corrige los errores en el formulario.')
    else:
        form = LibroForm()
    
    # Formularios para crear nuevos elementos
    autor_form = AutorForm()
    editorial_form = EditorialForm()
    categoria_form = CategoriaForm()
    
    return render(request, 'admin/crear_libro.html', {
        'form': form,
        'autor_form': autor_form,
        'editorial_form': editorial_form,
        'categoria_form': categoria_form
    })


@login_required
@user_passes_test(is_admin)
def editar_libro(request, isbn):
    """Vista para editar un libro existente"""
    libro = get_object_or_404(Libro, isbn=isbn)
    
    if request.method == 'POST':
        form = LibroForm(request.POST, request.FILES, instance=libro)
        if form.is_valid():
            form.save()
            messages.success(request, f'Libro "{libro.titulo}" actualizado exitosamente.')
            return redirect('catalogo_libros')
        else:
            messages.error(request, 'Por favor, corrige los errores en el formulario.')
    else:
        form = LibroForm(instance=libro)
    
    # Formularios para crear nuevos elementos
    autor_form = AutorForm()
    editorial_form = EditorialForm()
    categoria_form = CategoriaForm()
    
    return render(request, 'admin/crear_libro.html', {
        'form': form, 
        'libro': libro,
        'autor_form': autor_form,
        'editorial_form': editorial_form,
        'categoria_form': categoria_form
    })


@login_required
@user_passes_test(is_admin)
def eliminar_libro(request, isbn):
    """Vista para eliminar un libro"""
    libro = get_object_or_404(Libro, isbn=isbn)
    
    if request.method == 'POST':
        titulo = libro.titulo
        libro.delete()
        messages.success(request, f'Libro "{titulo}" eliminado exitosamente.')
        return redirect('catalogo_libros')
    
    return render(request, 'admin/eliminar_libro.html', {'libro': libro})


# =============================================================================
# EXPORTACIÓN DE REPORTES (Solo administradores)
# =============================================================================

@login_required
@user_passes_test(is_admin)
def exportar_libros_excel(request):
    """Exportar lista de libros a Excel"""
    # Crear workbook
    workbook = openpyxl.Workbook()
    worksheet = workbook.active
    worksheet.title = 'Catálogo de Libros'
    
    # Obtener libros con filtros aplicados
    libros = Libro.objects.select_related('autor', 'editorial', 'categoria').all()
    form = FiltroLibrosForm(request.GET)
    
    if form.is_valid():
        if form.cleaned_data.get('titulo'):
            titulo = form.cleaned_data['titulo']
            libros = libros.filter(
                Q(titulo__icontains=titulo) |
                Q(isbn__icontains=titulo) |
                Q(autor__nombre__icontains=titulo) |
                Q(autor__apellido__icontains=titulo)
            )
        if form.cleaned_data.get('autor'):
            libros = libros.filter(autor=form.cleaned_data['autor'])
        if form.cleaned_data.get('categoria'):
            libros = libros.filter(categoria=form.cleaned_data['categoria'])
        if form.cleaned_data.get('editorial'):
            libros = libros.filter(editorial=form.cleaned_data['editorial'])
    
    # Encabezados
    headers = ['ISBN', 'Título', 'Autor', 'Editorial', 'Categoría', 'Año', 'Páginas', 'Idioma', 'Descripción', 'Fecha Registro']
    for col, header in enumerate(headers, 1):
        cell = worksheet.cell(row=1, column=col, value=header)
        cell.font = openpyxl.styles.Font(bold=True)
        cell.fill = openpyxl.styles.PatternFill(start_color='CCCCCC', end_color='CCCCCC', fill_type='solid')
    
    # Datos
    for row, libro in enumerate(libros, 2):
        worksheet.cell(row=row, column=1, value=libro.isbn)
        worksheet.cell(row=row, column=2, value=libro.titulo)
        worksheet.cell(row=row, column=3, value=libro.autor.get_nombre_completo())
        worksheet.cell(row=row, column=4, value=libro.editorial.nombre)
        worksheet.cell(row=row, column=5, value=libro.categoria.nombre)
        worksheet.cell(row=row, column=6, value=libro.año_publicacion)
        worksheet.cell(row=row, column=7, value=libro.num_paginas)
        worksheet.cell(row=row, column=8, value=libro.get_idioma_display())
        worksheet.cell(row=row, column=9, value=libro.descripcion or 'Sin descripción')
        worksheet.cell(row=row, column=10, value=libro.fecha_registro.strftime('%d/%m/%Y %H:%M') if hasattr(libro, 'fecha_registro') else 'N/A')
    
    # Ajustar ancho de columnas
    for column in worksheet.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        worksheet.column_dimensions[column_letter].width = adjusted_width
    
    # Respuesta HTTP
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="catalogo_libros_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx"'
    
    workbook.save(response)
    return response


@login_required
@user_passes_test(is_admin)
def exportar_libros_pdf(request):
    """Exportar lista de libros a PDF"""
    # Crear respuesta HTTP
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="catalogo_libros_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
    
    # Crear documento PDF
    doc = SimpleDocTemplate(response, pagesize=A4)
    elements = []
    
    # Estilos
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=30,
        textColor=colors.darkblue,
        alignment=1  # Centrado
    )
    
    # Título
    elements.append(Paragraph("Catálogo de Libros - Ev2Alvarez", title_style))
    elements.append(Spacer(1, 20))
    
    # Obtener libros
    libros = Libro.objects.select_related('autor', 'editorial', 'categoria').all()
    form = FiltroLibrosForm(request.GET)
    
    if form.is_valid():
        if form.cleaned_data.get('titulo'):
            titulo = form.cleaned_data['titulo']
            libros = libros.filter(
                Q(titulo__icontains=titulo) |
                Q(isbn__icontains=titulo) |
                Q(autor__nombre__icontains=titulo) |
                Q(autor__apellido__icontains=titulo)
            )
        if form.cleaned_data.get('autor'):
            libros = libros.filter(autor=form.cleaned_data['autor'])
        if form.cleaned_data.get('categoria'):
            libros = libros.filter(categoria=form.cleaned_data['categoria'])
        if form.cleaned_data.get('editorial'):
            libros = libros.filter(editorial=form.cleaned_data['editorial'])
    
    # Datos de la tabla
    data = [['ISBN', 'Título', 'Autor', 'Editorial', 'Categoría', 'Año', 'Páginas', 'Idioma']]
    
    for libro in libros:
        data.append([
            libro.isbn[:15] + '...' if len(libro.isbn) > 15 else libro.isbn,
            libro.titulo[:25] + '...' if len(libro.titulo) > 25 else libro.titulo,
            libro.autor.get_nombre_completo()[:20] + '...' if len(libro.autor.get_nombre_completo()) > 20 else libro.autor.get_nombre_completo(),
            libro.editorial.nombre[:18] + '...' if len(libro.editorial.nombre) > 18 else libro.editorial.nombre,
            libro.categoria.nombre[:12] + '...' if len(libro.categoria.nombre) > 12 else libro.categoria.nombre,
            str(libro.año_publicacion),
            str(libro.num_paginas),
            libro.get_idioma_display()[:8] + '...' if len(libro.get_idioma_display()) > 8 else libro.get_idioma_display()
        ])
    
    # Crear tabla
    table = Table(data, colWidths=[1*inch, 1.8*inch, 1.3*inch, 1.1*inch, 0.8*inch, 0.5*inch, 0.5*inch, 0.6*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table)
    
    # Información detallada de cada libro
    elements.append(Spacer(1, 30))
    elements.append(Paragraph("INFORMACIÓN DETALLADA", title_style))
    elements.append(Spacer(1, 10))
    
    for libro in libros[:20]:  # Limitar a los primeros 20 para evitar PDFs muy grandes
        elements.append(Paragraph(f"<b>ISBN:</b> {libro.isbn}", styles['Normal']))
        elements.append(Paragraph(f"<b>Título:</b> {libro.titulo}", styles['Normal']))
        elements.append(Paragraph(f"<b>Autor:</b> {libro.autor.get_nombre_completo()}", styles['Normal']))
        elements.append(Paragraph(f"<b>Editorial:</b> {libro.editorial.nombre}", styles['Normal']))
        elements.append(Paragraph(f"<b>Categoría:</b> {libro.categoria.nombre}", styles['Normal']))
        elements.append(Paragraph(f"<b>Año:</b> {libro.año_publicacion} | <b>Páginas:</b> {libro.num_paginas} | <b>Idioma:</b> {libro.get_idioma_display()}", styles['Normal']))
        if libro.descripcion:
            elements.append(Paragraph(f"<b>Descripción:</b> {libro.descripcion[:200]}{'...' if len(libro.descripcion) > 200 else ''}", styles['Normal']))
        elements.append(Spacer(1, 10))
    
    if libros.count() > 20:
        elements.append(Paragraph(f"<i>Nota: Se muestran solo los primeros 20 libros de {libros.count()} total. Para ver todos los libros, use la exportación a Excel.</i>", styles['Normal']))
    
    # Información adicional
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"Total de libros: {libros.count()}", styles['Normal']))
    elements.append(Paragraph(f"Generado el: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", styles['Normal']))
    
    # Construir PDF
    doc.build(elements)
    return response


@login_required
@user_passes_test(is_admin)
def crear_autor_ajax(request):
    """Vista AJAX para crear un nuevo autor"""
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            autor = form.save()
            return JsonResponse({
                'success': True,
                'autor_id': autor.id,
                'autor_nombre': autor.get_nombre_completo(),
                'message': f'Autor "{autor.get_nombre_completo()}" creado exitosamente.'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors,
                'message': 'Por favor, corrige los errores en el formulario.'
            })
    
    return JsonResponse({'success': False, 'message': 'Método no permitido.'})


@login_required
@user_passes_test(is_admin)
def crear_editorial_ajax(request):
    """Vista AJAX para crear una nueva editorial"""
    if request.method == 'POST':
        form = EditorialForm(request.POST)
        if form.is_valid():
            editorial = form.save()
            return JsonResponse({
                'success': True,
                'editorial_id': editorial.id,
                'editorial_nombre': editorial.nombre,
                'message': f'Editorial "{editorial.nombre}" creada exitosamente.'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors,
                'message': 'Por favor, corrige los errores en el formulario.'
            })
    
    return JsonResponse({'success': False, 'message': 'Método no permitido.'})


@login_required
@user_passes_test(is_admin)
def crear_categoria_ajax(request):
    """Vista AJAX para crear una nueva categoría"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            return JsonResponse({
                'success': True,
                'categoria_id': categoria.id,
                'categoria_nombre': categoria.nombre,
                'message': f'Categoría "{categoria.nombre}" creada exitosamente.'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors,
                'message': 'Por favor, corrige los errores en el formulario.'
            })
    
    return JsonResponse({'success': False, 'message': 'Método no permitido.'})
