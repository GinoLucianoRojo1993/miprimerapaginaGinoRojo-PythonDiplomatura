# TuPrimeraPaginaRojo

Tercera entrega - Tu primera página en Django (patrón MVT).

## Requisitos cumplidos

- Proyecto Django con patrón MVT.
- Herencia de plantillas (`base.html` y plantillas hijas).
- 3 modelos en `blog/models.py`: `Autor`, `Categoria`, `Post`.
- Formularios para insertar datos para cada modelo (`forms.py` + vistas correspondiente).
- Formulario para buscar Posts en la BD (`BuscarPostForm` + vista `buscar_post`).
- README con explicación de uso.

## Cómo ejecutar el proyecto

1. Clonar el repositorio (o descargar este zip y entrar a la carpeta):

   ```bash
   cd TuPrimeraPaginaRojo
   ```

2. Crear y activar entorno virtual (opcional pero recomendado):

   ```bash
   python -m venv venv
   # En Linux/Mac
   source venv/bin/activate
   # En Windows
   # venv\Scripts\activate
   ```

3. Instalar dependencias:

   ```bash
   pip install django
   ```

4. Aplicar migraciones:

   ```bash
   python manage.py migrate
   ```

5. Crear superusuario (opcional, para entrar al admin):

   ```bash
   python manage.py createsuperuser
   ```

6. Ejecutar el servidor:

   ```bash
   python manage.py runserver
   ```

7. Abrir en el navegador:

   - Página principal: `http://127.0.0.1:8000/`
   - Admin: `http://127.0.0.1:8000/admin/`

## Orden para probar las funcionalidades

1. **Crear un Autor**  
   - Ir a `Nuevo Autor` en el menú (URL: `/autor/nuevo/`).  
   - Completar el formulario y guardar.

2. **Crear una Categoría**  
   - Ir a `Nueva Categoría` (URL: `/categoria/nueva/`).  
   - Completar y guardar.

3. **Crear un Post**  
   - Ir a `Nuevo Post` (URL: `/post/nuevo/`).  
   - Elegir autor y categoría creados antes, completar título y contenido.

4. **Ver el inicio**  
   - Ir a `Inicio` (URL: `/`).  
   - Se muestran los últimos posts creados.

5. **Buscar un Post**  
   - Ir a `Buscar Post` (URL: `/buscar/`).  
   - Escribir parte del título de un Post y ver los resultados.
