from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Página principal
    path('', views.index, name='index'),
    
    # Autenticación
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register_view, name='register'),
    
    # Perfil de usuario
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/password/', views.change_password, name='change_password'),
    
    # Catálogo público de libros
    path('catalogo/', views.catalogo_libros, name='catalogo_libros'),
    
    # Administración de libros (solo administradores)
    path('gestion/libros/', views.lista_libros_admin, name='lista_libros_admin'),
    path('gestion/libros/crear/', views.crear_libro, name='crear_libro'),
    path('gestion/libros/editar/<str:isbn>/', views.editar_libro, name='editar_libro'),
    path('gestion/libros/eliminar/<str:isbn>/', views.eliminar_libro, name='eliminar_libro'),
    
    # Exportación de reportes (solo administradores)
    path('gestion/exportar/libros/excel/', views.exportar_libros_excel, name='exportar_libros_excel'),
    path('gestion/exportar/libros/pdf/', views.exportar_libros_pdf, name='exportar_libros_pdf'),
    
    # Vistas AJAX para crear elementos desde formularios
    path('ajax/crear-autor/', views.crear_autor_ajax, name='crear_autor_ajax'),
    path('ajax/crear-editorial/', views.crear_editorial_ajax, name='crear_editorial_ajax'),
    path('ajax/crear-categoria/', views.crear_categoria_ajax, name='crear_categoria_ajax'),
]