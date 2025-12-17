# Módulo gestion_clases

### Estructura de carpetas

extra-addons/gestion_clases/
- __init__.py
- __manifest__.py
- demo/
  - demo.xml
- controllers/
  - __init__.py
  - controllers.py
- models/
  - __init__.py
  - models.py
- security/
  - ir.model.access.csv
- views/
  - templates.xml
  - views.xml
----
### Archivos principales

Durante la revisión se aplicaron las siguientes correcciones:
- `__manifest__.py`  : Metadatos del módulo (nombre, dependencias, archivos data, instalable, etc.). Para este ejercicio en particular lo que usé fue **demo** y **data** para poner datos de demostración.
- `models/models.py` : Definición del modelo. Lo nuevo en esta práctica es el uso de fields.Selection para definir un campo con opciones predefinidas y **horas_anuales** como campo computado.
- `views/views.xml`  : Definición de vistas (list, form, kanban) para el modelo.
- `demo/demo.xml`    : Datos de demostración.
---
### Capturas de pantalla
Vista de formulario.
![1.PNG](../../img/1.PNG)

Vista de lista.
![2.PNG](../../img/2.PNG)

Vista Kanban.
![3.PNG](../../img/3.PNG)

Datos guardados en la base de datos.
![4.PNG](../../img/4.PNG)
