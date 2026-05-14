# Arquitectura del Sistema

## Descripcion general
La solucion implementa una arquitectura web sencilla en tres capas:
- **presentacion**: plantillas HTML con Jinja2 y JavaScript para interaccion del usuario,
- **logica**: rutas Flask y servicio de transformacion XML,
- **datos**: modelo `Product` persistido con SQLAlchemy.

Esta organizacion facilita la defensa academica porque separa claramente el formulario CRUD, las reglas del reporte y la base de datos.

## Componentes
- `app.py`: contiene configuracion de Flask, rutas CRUD, reportes y validaciones.
- `config.py`: centraliza variables de entorno para local y Render.
- `models.py`: define la entidad `Product`.
- `services/xml_service.py`: transforma los datos del inventario a XML y calcula metricas.
- `templates/index.html`: interfaz CRUD.
- `templates/reportes.html`: vista de reportes XML.
- `static/js/app.js`: filtro por categoria.
- `static/js/reportes.js`: construccion visual del arbol XML.
- `static/css/styles.css`: estilos de la interfaz.

## Flujo de datos
```mermaid
flowchart TD
    Usuario[Usuario] --> Interfaz[InterfazWeb]
    Interfaz --> FlaskRoutes[RutasFlask]
    FlaskRoutes --> ProductModel[ProductModel]
    ProductModel --> Database[(BaseDeDatos)]
    FlaskRoutes --> XmlService[XmlService]
    XmlService --> ReporteView[VistaReportes]
    ReporteView --> Usuario
```

## Flujo CRUD
1. El usuario abre la vista principal.
2. Completa el formulario para registrar o editar un producto.
3. Flask valida los datos y los guarda en la base.
4. La tabla se refresca mostrando el nuevo estado del inventario.
5. Si el stock es menor o igual al umbral configurado, el producto aparece resaltado.

## Flujo del reporte XML
1. Flask consulta todos los productos almacenados.
2. `xml_service.py` construye el documento XML.
3. El mismo servicio calcula:
   - cantidad de productos,
   - valor total del inventario,
   - total y porcentaje por categoria.
4. La vista `reportes.html` muestra:
   - el XML serializado,
   - el arbol XML generado con JavaScript,
   - las metricas del informe.

## Persistencia
- En local, la aplicacion usa `SQLite` por defecto para facilitar pruebas rapidas.
- En Render, la variable `DATABASE_URL` apunta a `PostgreSQL`, asegurando persistencia real en la nube.

## Justificacion academica
La propuesta cumple el enunciado solicitado porque:
- implementa un CRUD completo de un tema libre,
- utiliza servicios web accesibles desde navegador,
- genera y muestra XML como informe estructurado,
- incorpora calculos cuantitativos de total y porcentaje,
- demuestra aprendizaje independiente mediante funciones extra de analisis visual.
