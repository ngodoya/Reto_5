# Reto_5
# Introducción a la Estructuración del Paquete Shape

El código original de la clase `Shape` y sus dependencias (`Point`, `Line` y subtipos) se reorganizó en un paquete de Python.
## Enfoque: Módulos Individuales con Herencia e Importación (`shape_package_separated`)
* **Solución:** Se dividió el código de forma de modulos según su dominio y responsabilidad en tres archivos independientes: `base.py`, `rectangle.py` y `triangle.py`.
* **Mecanismo:** * `base.py` define las estructuras fundamentales: `Point`, `Line` y la clase abstracta `Shape`.
  * `rectangle.py` y `triangle.py` importan los componentes base utilizando **importaciones relativas** (`from .base import ...`) y extienden la funcionalidad mediante herencia.
  * `__init__.py` consolida y unifica las interfaces para que el usuario final pueda importar cualquier figura desde la raíz del paquete de manera transparente.