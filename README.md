# Sistema CRUD de Inventario con Reportes XML

## Enunciado
Desarrollar un servicio web desplegable en la nube que implemente un formulario tipo CRUD sobre un tema libre. Para este proyecto se eligio el tema **inventario de productos**, permitiendo registrar, actualizar, consultar y eliminar productos desde una interfaz web.

Ademas, el sistema debe generar informes con las siguientes caracteristicas:
- visualizacion del arbol XML,
- calculo del valor total del inventario,
- porcentaje del valor aportado por cada categoria,
- transformacion de los datos almacenados hacia XML.

Como aprendizaje independiente se agrego una funcionalidad creativa adicional:
- deteccion visual de productos con stock bajo,
- filtro dinamico por categoria,
- datos demostrativos iniciales para facilitar la exposicion del sistema.

## Arquitectura resumida
- `Flask` para las rutas web y renderizado de vistas.
- `Flask-SQLAlchemy` para persistencia.
- `PostgreSQL en Render` para despliegue productivo.
- `SQLite` como base local por defecto.
- `Jinja2 + JavaScript` para formulario CRUD, filtros y arbol XML.

Consulta la explicacion completa en [`docs/arquitectura.md`](docs/arquitectura.md).

## Requerimientos cubiertos
1. Formulario web tipo CRUD sobre inventario de productos.
2. Generacion de XML a partir de datos persistidos.
3. Visualizacion del arbol XML.
4. Calculo del valor total del inventario.
5. Porcentaje por categoria dentro del informe.
6. Funcionalidad creativa extra con enfoque de aprendizaje independiente.

## Estructura del proyecto
```text
app.py
config.py
models.py
services/xml_service.py
templates/
static/
docs/arquitectura.md
render.yaml
requirements.txt
```

## Ejecucion local
1. Crear un entorno virtual:
   ```bash
   python -m venv .venv
   ```
2. Activarlo:
   - Windows PowerShell:
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
3. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar la aplicacion:
   ```bash
   python app.py
   ```
5. Abrir en el navegador:
   - `http://127.0.0.1:5000`

## Despliegue en Render
1. Subir este proyecto a un repositorio GitHub.
2. En Render, crear un nuevo servicio usando el archivo `render.yaml`.
3. Confirmar la creacion de la base de datos PostgreSQL `inventario-db`.
4. Esperar a que Render instale dependencias y publique la aplicacion.
5. Abrir la URL publica generada por Render.

El archivo `render.yaml` ya enlaza la variable `DATABASE_URL` con la base de datos administrada por Render.

## Rutas principales
- `/` muestra el CRUD de productos.
- `/reportes` muestra el informe XML, el valor total y los porcentajes.
- `/reportes/xml` devuelve el XML generado.
- `/health` permite validar que el servicio esta activo.

## Funcionalidad creativa
La parte de aprendizaje independiente se refleja en dos elementos que no eran obligatorios:
- resaltado automatico de productos con stock bajo,
- filtro por categoria sin recargar la pagina.

Estas mejoras aportan valor academico porque muestran iniciativa personal y mejoran la experiencia del usuario.
