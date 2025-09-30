from django.core.management.base import BaseCommand
from RubenApp.models import Libro, Autor, Editorial, Categoria
from datetime import date

class Command(BaseCommand):
    help = 'Inserta 50 libros de ejemplo en la base de datos'

    def handle(self, *args, **options):
        self.stdout.write('Iniciando inserción de datos de ejemplo...')
        
        # Crear Categorías
        categorias_data = [
            {'nombre': 'Ficción', 'descripcion': 'Novelas y cuentos de ficción'},
            {'nombre': 'Ciencia', 'descripcion': 'Libros de ciencias exactas y naturales'},
            {'nombre': 'Historia', 'descripcion': 'Libros de historia mundial y local'},
            {'nombre': 'Biografía', 'descripcion': 'Biografías de personajes importantes'},
            {'nombre': 'Tecnología', 'descripcion': 'Libros sobre tecnología y programación'},
            {'nombre': 'Filosofía', 'descripcion': 'Obras filosóficas y de pensamiento'},
            {'nombre': 'Literatura Clásica', 'descripcion': 'Grandes obras de la literatura universal'},
            {'nombre': 'Ciencia Ficción', 'descripcion': 'Novelas de ciencia ficción y fantasía'},
            {'nombre': 'Educación', 'descripcion': 'Libros educativos y pedagógicos'},
            {'nombre': 'Arte', 'descripcion': 'Libros sobre arte, pintura y cultura'},
        ]
        
        categorias = {}
        for cat_data in categorias_data:
            categoria, created = Categoria.objects.get_or_create(
                nombre=cat_data['nombre'],
                defaults={'descripcion': cat_data['descripcion']}
            )
            categorias[cat_data['nombre']] = categoria
            if created:
                self.stdout.write(f'Categoría creada: {categoria.nombre}')

        # Crear Editoriales
        editoriales_data = [
            {'nombre': 'Penguin Random House', 'pais': 'Estados Unidos', 'año_fundacion': 1927},
            {'nombre': 'Planeta', 'pais': 'España', 'año_fundacion': 1949},
            {'nombre': 'Santillana', 'pais': 'España', 'año_fundacion': 1960},
            {'nombre': 'Alfaguara', 'pais': 'España', 'año_fundacion': 1964},
            {'nombre': 'Anagrama', 'pais': 'España', 'año_fundacion': 1969},
            {'nombre': 'Tusquets', 'pais': 'España', 'año_fundacion': 1969},
            {'nombre': 'Cátedra', 'pais': 'España', 'año_fundacion': 1973},
            {'nombre': 'McGraw-Hill', 'pais': 'Estados Unidos', 'año_fundacion': 1888},
            {'nombre': 'Oxford University Press', 'pais': 'Reino Unido', 'año_fundacion': 1586},
            {'nombre': 'Editorial Crítica', 'pais': 'España', 'año_fundacion': 1976},
        ]
        
        editoriales = {}
        for edit_data in editoriales_data:
            editorial, created = Editorial.objects.get_or_create(
                nombre=edit_data['nombre'],
                defaults={
                    'pais': edit_data['pais'],
                    'año_fundacion': edit_data['año_fundacion']
                }
            )
            editoriales[edit_data['nombre']] = editorial
            if created:
                self.stdout.write(f'Editorial creada: {editorial.nombre}')

        # Crear Autores
        autores_data = [
            {'nombre': 'Gabriel', 'apellido': 'García Márquez', 'nacionalidad': 'Colombiana', 'fecha_nacimiento': date(1927, 3, 6)},
            {'nombre': 'Isabel', 'apellido': 'Allende', 'nacionalidad': 'Chilena', 'fecha_nacimiento': date(1942, 8, 2)},
            {'nombre': 'Mario', 'apellido': 'Vargas Llosa', 'nacionalidad': 'Peruana', 'fecha_nacimiento': date(1936, 3, 28)},
            {'nombre': 'Jorge Luis', 'apellido': 'Borges', 'nacionalidad': 'Argentina', 'fecha_nacimiento': date(1899, 8, 24)},
            {'nombre': 'Julio', 'apellido': 'Cortázar', 'nacionalidad': 'Argentina', 'fecha_nacimiento': date(1914, 8, 26)},
            {'nombre': 'Miguel', 'apellido': 'de Cervantes', 'nacionalidad': 'Española', 'fecha_nacimiento': date(1547, 9, 29)},
            {'nombre': 'Federico', 'apellido': 'García Lorca', 'nacionalidad': 'Española', 'fecha_nacimiento': date(1898, 6, 5)},
            {'nombre': 'Pablo', 'apellido': 'Neruda', 'nacionalidad': 'Chilena', 'fecha_nacimiento': date(1904, 7, 12)},
            {'nombre': 'Octavio', 'apellido': 'Paz', 'nacionalidad': 'Mexicana', 'fecha_nacimiento': date(1914, 3, 31)},
            {'nombre': 'Carlos', 'apellido': 'Fuentes', 'nacionalidad': 'Mexicana', 'fecha_nacimiento': date(1928, 11, 11)},
            {'nombre': 'Isaac', 'apellido': 'Asimov', 'nacionalidad': 'Estadounidense', 'fecha_nacimiento': date(1920, 1, 2)},
            {'nombre': 'Arthur C.', 'apellido': 'Clarke', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1917, 12, 16)},
            {'nombre': 'Ray', 'apellido': 'Bradbury', 'nacionalidad': 'Estadounidense', 'fecha_nacimiento': date(1920, 8, 22)},
            {'nombre': 'Frank', 'apellido': 'Herbert', 'nacionalidad': 'Estadounidense', 'fecha_nacimiento': date(1920, 10, 8)},
            {'nombre': 'George', 'apellido': 'Orwell', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1903, 6, 25)},
            {'nombre': 'Aldous', 'apellido': 'Huxley', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1894, 7, 26)},
            {'nombre': 'Ernest', 'apellido': 'Hemingway', 'nacionalidad': 'Estadounidense', 'fecha_nacimiento': date(1899, 7, 21)},
            {'nombre': 'Virginia', 'apellido': 'Woolf', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1882, 1, 25)},
            {'nombre': 'Jane', 'apellido': 'Austen', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1775, 12, 16)},
            {'nombre': 'Charles', 'apellido': 'Dickens', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1812, 2, 7)},
            {'nombre': 'William', 'apellido': 'Shakespeare', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1564, 4, 26)},
            {'nombre': 'Leo', 'apellido': 'Tolstoy', 'nacionalidad': 'Rusa', 'fecha_nacimiento': date(1828, 9, 9)},
            {'nombre': 'Fyodor', 'apellido': 'Dostoevsky', 'nacionalidad': 'Rusa', 'fecha_nacimiento': date(1821, 11, 11)},
            {'nombre': 'Albert', 'apellido': 'Einstein', 'nacionalidad': 'Alemana', 'fecha_nacimiento': date(1879, 3, 14)},
            {'nombre': 'Stephen', 'apellido': 'Hawking', 'nacionalidad': 'Británica', 'fecha_nacimiento': date(1942, 1, 8)},
        ]
        
        autores = {}
        for autor_data in autores_data:
            autor, created = Autor.objects.get_or_create(
                nombre=autor_data['nombre'],
                apellido=autor_data['apellido'],
                defaults={
                    'nacionalidad': autor_data['nacionalidad'],
                    'fecha_nacimiento': autor_data['fecha_nacimiento']
                }
            )
            autores[f"{autor_data['nombre']} {autor_data['apellido']}"] = autor
            if created:
                self.stdout.write(f'Autor creado: {autor.get_nombre_completo()}')

        # Crear Libros
        libros_data = [
            # Ficción
            {'isbn': '9780307387080', 'titulo': 'Cien años de soledad', 'autor': 'Gabriel García Márquez', 'editorial': 'Penguin Random House', 'categoria': 'Ficción', 'año': 1967, 'paginas': 417, 'idioma': 'es'},
            {'isbn': '9780060883287', 'titulo': 'La casa de los espíritus', 'autor': 'Isabel Allende', 'editorial': 'Planeta', 'categoria': 'Ficción', 'año': 1982, 'paginas': 448, 'idioma': 'es'},
            {'isbn': '9780374530532', 'titulo': 'Conversación en La Catedral', 'autor': 'Mario Vargas Llosa', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 1969, 'paginas': 728, 'idioma': 'es'},
            {'isbn': '9780802130303', 'titulo': 'Rayuela', 'autor': 'Julio Cortázar', 'editorial': 'Santillana', 'categoria': 'Ficción', 'año': 1963, 'paginas': 635, 'idioma': 'es'},
            {'isbn': '9780140449242', 'titulo': 'El Quijote de la Mancha', 'autor': 'Miguel de Cervantes', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1605, 'paginas': 863, 'idioma': 'es'},
            
            # Literatura Clásica
            {'isbn': '9780141182803', 'titulo': 'Orgullo y Prejuicio', 'autor': 'Jane Austen', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1813, 'paginas': 432, 'idioma': 'en'},
            {'isbn': '9780486284729', 'titulo': 'Hamlet', 'autor': 'William Shakespeare', 'editorial': 'Oxford University Press', 'categoria': 'Literatura Clásica', 'año': 1603, 'paginas': 342, 'idioma': 'en'},
            {'isbn': '9780679783268', 'titulo': 'Guerra y Paz', 'autor': 'Leo Tolstoy', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1869, 'paginas': 1225, 'idioma': 'en'},
            {'isbn': '9780486411095', 'titulo': 'Crimen y Castigo', 'autor': 'Fyodor Dostoevsky', 'editorial': 'Oxford University Press', 'categoria': 'Literatura Clásica', 'año': 1866, 'paginas': 671, 'idioma': 'en'},
            {'isbn': '9780141439518', 'titulo': 'Oliver Twist', 'autor': 'Charles Dickens', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1838, 'paginas': 424, 'idioma': 'en'},
            
            # Ciencia Ficción
            {'isbn': '9780553293357', 'titulo': 'Fundación', 'autor': 'Isaac Asimov', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1951, 'paginas': 244, 'idioma': 'en'},
            {'isbn': '9780345391803', 'titulo': '2001: Una Odisea del Espacio', 'autor': 'Arthur C. Clarke', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1968, 'paginas': 297, 'idioma': 'en'},
            {'isbn': '9781451673319', 'titulo': 'Fahrenheit 451', 'autor': 'Ray Bradbury', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1953, 'paginas': 249, 'idioma': 'en'},
            {'isbn': '9780441172719', 'titulo': 'Dune', 'autor': 'Frank Herbert', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1965, 'paginas': 688, 'idioma': 'en'},
            {'isbn': '9780452284234', 'titulo': '1984', 'autor': 'George Orwell', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1949, 'paginas': 328, 'idioma': 'en'},
            {'isbn': '9780060850524', 'titulo': 'Un Mundo Feliz', 'autor': 'Aldous Huxley', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1932, 'paginas': 311, 'idioma': 'en'},
            
            # Ciencia
            {'isbn': '9780553380163', 'titulo': 'Una Breve Historia del Tiempo', 'autor': 'Stephen Hawking', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia', 'año': 1988, 'paginas': 256, 'idioma': 'en'},
            {'isbn': '9780486600059', 'titulo': 'Teoría de la Relatividad', 'autor': 'Albert Einstein', 'editorial': 'Oxford University Press', 'categoria': 'Ciencia', 'año': 1916, 'paginas': 188, 'idioma': 'en'},
            
            # Ficción Contemporánea
            {'isbn': '9788420635057', 'titulo': 'El Aleph', 'autor': 'Jorge Luis Borges', 'editorial': 'Anagrama', 'categoria': 'Ficción', 'año': 1949, 'paginas': 174, 'idioma': 'es'},
            {'isbn': '9788437604947', 'titulo': 'Bodas de Sangre', 'autor': 'Federico García Lorca', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1933, 'paginas': 128, 'idioma': 'es'},
            {'isbn': '9788437625423', 'titulo': 'Veinte Poemas de Amor', 'autor': 'Pablo Neruda', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1924, 'paginas': 96, 'idioma': 'es'},
            {'isbn': '9788437622546', 'titulo': 'El Laberinto de la Soledad', 'autor': 'Octavio Paz', 'editorial': 'Cátedra', 'categoria': 'Filosofía', 'año': 1950, 'paginas': 191, 'idioma': 'es'},
            {'isbn': '9788420634258', 'titulo': 'La Región más Transparente', 'autor': 'Carlos Fuentes', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 1958, 'paginas': 498, 'idioma': 'es'},
            
            # Más Ficción
            {'isbn': '9780099908401', 'titulo': 'Al Faro', 'autor': 'Virginia Woolf', 'editorial': 'Oxford University Press', 'categoria': 'Literatura Clásica', 'año': 1927, 'paginas': 209, 'idioma': 'en'},
            {'isbn': '9780684801223', 'titulo': 'El Viejo y el Mar', 'autor': 'Ernest Hemingway', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1952, 'paginas': 127, 'idioma': 'en'},
            
            # Libros adicionales para completar 50
            {'isbn': '9788432217141', 'titulo': 'Pedro Páramo', 'autor': 'Juan Rulfo', 'editorial': 'Planeta', 'categoria': 'Ficción', 'año': 1955, 'paginas': 124, 'idioma': 'es'},
            {'isbn': '9788420674223', 'titulo': 'La Ciudad y los Perros', 'autor': 'Mario Vargas Llosa', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 1963, 'paginas': 409, 'idioma': 'es'},
            {'isbn': '9788437604954', 'titulo': 'Romance del Conde Arnaldos', 'autor': 'Federico García Lorca', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1928, 'paginas': 85, 'idioma': 'es'},
            {'isbn': '9788478884456', 'titulo': 'Ficciones', 'autor': 'Jorge Luis Borges', 'editorial': 'Anagrama', 'categoria': 'Ficción', 'año': 1944, 'paginas': 158, 'idioma': 'es'},
            {'isbn': '9788420633442', 'titulo': 'Aura', 'autor': 'Carlos Fuentes', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 1962, 'paginas': 62, 'idioma': 'es'},
            {'isbn': '9788437605123', 'titulo': 'Canto General', 'autor': 'Pablo Neruda', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1950, 'paginas': 543, 'idioma': 'es'},
            {'isbn': '9788437622553', 'titulo': 'Libertad bajo Palabra', 'autor': 'Octavio Paz', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1958, 'paginas': 267, 'idioma': 'es'},
            {'isbn': '9780553277470', 'titulo': 'Yo, Robot', 'autor': 'Isaac Asimov', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1950, 'paginas': 253, 'idioma': 'en'},
            {'isbn': '9780345350497', 'titulo': 'Cita con Rama', 'autor': 'Arthur C. Clarke', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1973, 'paginas': 301, 'idioma': 'en'},
            {'isbn': '9781451678192', 'titulo': 'Crónicas Marcianas', 'autor': 'Ray Bradbury', 'editorial': 'Penguin Random House', 'categoria': 'Ciencia Ficción', 'año': 1950, 'paginas': 222, 'idioma': 'en'},
            {'isbn': '9780141182605', 'titulo': 'Emma', 'autor': 'Jane Austen', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1815, 'paginas': 474, 'idioma': 'en'},
            {'isbn': '9780486415666', 'titulo': 'Romeo y Julieta', 'autor': 'William Shakespeare', 'editorial': 'Oxford University Press', 'categoria': 'Literatura Clásica', 'año': 1597, 'paginas': 183, 'idioma': 'en'},
            {'isbn': '9780679734528', 'titulo': 'Anna Karenina', 'autor': 'Leo Tolstoy', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1878, 'paginas': 964, 'idioma': 'en'},
            {'isbn': '9780486411088', 'titulo': 'Los Hermanos Karamazov', 'autor': 'Fyodor Dostoevsky', 'editorial': 'Oxford University Press', 'categoria': 'Literatura Clásica', 'año': 1880, 'paginas': 824, 'idioma': 'en'},
            {'isbn': '9780141439600', 'titulo': 'David Copperfield', 'autor': 'Charles Dickens', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1850, 'paginas': 882, 'idioma': 'en'},
            {'isbn': '9780099518471', 'titulo': 'Mrs. Dalloway', 'autor': 'Virginia Woolf', 'editorial': 'Oxford University Press', 'categoria': 'Literatura Clásica', 'año': 1925, 'paginas': 194, 'idioma': 'en'},
            {'isbn': '9780684830490', 'titulo': 'Por Quién Doblan las Campanas', 'autor': 'Ernest Hemingway', 'editorial': 'Penguin Random House', 'categoria': 'Literatura Clásica', 'año': 1940, 'paginas': 471, 'idioma': 'en'},
            {'isbn': '9780060929879', 'titulo': 'Rebelión en la Granja', 'autor': 'George Orwell', 'editorial': 'Penguin Random House', 'categoria': 'Ficción', 'año': 1945, 'paginas': 112, 'idioma': 'en'},
            {'isbn': '9780060850523', 'titulo': 'Las Puertas de la Percepción', 'autor': 'Aldous Huxley', 'editorial': 'Penguin Random House', 'categoria': 'Filosofía', 'año': 1954, 'paginas': 79, 'idioma': 'en'},
            {'isbn': '9788420675342', 'titulo': 'Los Cachorros', 'autor': 'Mario Vargas Llosa', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 1967, 'paginas': 113, 'idioma': 'es'},
            {'isbn': '9788420674230', 'titulo': 'La Fiesta del Chivo', 'autor': 'Mario Vargas Llosa', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 2000, 'paginas': 518, 'idioma': 'es'},
            {'isbn': '9788478884463', 'titulo': 'El Hacedor', 'autor': 'Jorge Luis Borges', 'editorial': 'Anagrama', 'categoria': 'Ficción', 'año': 1960, 'paginas': 108, 'idioma': 'es'},
            {'isbn': '9788437604961', 'titulo': 'La Casa de Bernarda Alba', 'autor': 'Federico García Lorca', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1936, 'paginas': 142, 'idioma': 'es'},
            {'isbn': '9788437605130', 'titulo': 'Residencia en la Tierra', 'autor': 'Pablo Neruda', 'editorial': 'Cátedra', 'categoria': 'Literatura Clásica', 'año': 1935, 'paginas': 324, 'idioma': 'es'},
            {'isbn': '9788420633459', 'titulo': 'La Muerte de Artemio Cruz', 'autor': 'Carlos Fuentes', 'editorial': 'Alfaguara', 'categoria': 'Ficción', 'año': 1962, 'paginas': 306, 'idioma': 'es'},
        ]

        # Necesitamos crear el autor Juan Rulfo que no está en la lista original
        autor_rulfo, created = Autor.objects.get_or_create(
            nombre='Juan',
            apellido='Rulfo',
            defaults={
                'nacionalidad': 'Mexicana',
                'fecha_nacimiento': date(1917, 5, 16)
            }
        )
        autores['Juan Rulfo'] = autor_rulfo
        if created:
            self.stdout.write(f'Autor creado: {autor_rulfo.get_nombre_completo()}')

        # Insertar libros
        libros_creados = 0
        for libro_data in libros_data:
            try:
                autor_nombre = libro_data['autor']
                if autor_nombre not in autores:
                    self.stdout.write(self.style.WARNING(f'Autor no encontrado: {autor_nombre}'))
                    continue
                
                libro, created = Libro.objects.get_or_create(
                    isbn=libro_data['isbn'],
                    defaults={
                        'titulo': libro_data['titulo'],
                        'autor': autores[autor_nombre],
                        'editorial': editoriales[libro_data['editorial']],
                        'categoria': categorias[libro_data['categoria']],
                        'año_publicacion': libro_data['año'],
                        'num_paginas': libro_data['paginas'],
                        'idioma': libro_data['idioma'],
                        'descripcion': f"Una excelente obra de {autor_nombre}. {libro_data['titulo']} es considerado un clásico de la literatura."
                    }
                )
                
                if created:
                    libros_creados += 1
                    self.stdout.write(f'Libro creado: {libro.titulo} - {libro.autor}')
                else:
                    self.stdout.write(f'Libro ya existe: {libro.titulo}')
                    
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Error creando libro {libro_data["titulo"]}: {str(e)}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'¡Proceso completado! Se crearon {libros_creados} libros nuevos.'
            )
        )
        self.stdout.write(
            self.style.SUCCESS(
                f'Total de libros en la base de datos: {Libro.objects.count()}'
            )
        )