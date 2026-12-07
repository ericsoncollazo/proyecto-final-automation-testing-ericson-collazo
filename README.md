# Framework de automatización de pruebas

Proyecto final de automatización de pruebas UI y API con Python. La base se organiza para usar Pytest, Selenium WebDriver, Requests y el patrón Page Object Model (POM), con SauceDemo como sitio objetivo.

## Tecnologías

- Python
- Pytest
- Selenium WebDriver
- Requests
- pytest-html

## Estructura

```text
pages/           Objetos de página para las pruebas UI
tests/ui/        Pruebas de interfaz de usuario
tests/api/       Pruebas de API
datos/           Datos externos de prueba
utils/           Utilidades compartidas
screenshots/     Capturas generadas durante la ejecución
reports/         Reportes de ejecución
logs/            Archivos de log
conftest.py      Fixtures y configuración compartida de Pytest
pytest.ini       Configuración de Pytest
requirements.txt Dependencias del proyecto
```

## Preparación

Creá el entorno virtual e instalá las dependencias desde PowerShell:

```powershell
python -m venv .venv
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
```

Los comandos usan directamente el Python del proyecto; no hace falta activar el entorno virtual.

## Ejecución

Para ejecutar los 14 casos y ver el resultado de cada uno:

```powershell
& ".\.venv\Scripts\python.exe" -m pytest -v
```

Los siete casos UI verifican el inicio de sesión, distintos errores de credenciales, la presencia de productos en el inventario y la actualización del carrito en SauceDemo. Para ellos necesitás Google Chrome instalado. Para ejecutar solo los casos UI:

```powershell
& ".\.venv\Scripts\python.exe" -m pytest -m ui -v
```

Los siete casos API cubren consulta, filtrado, creación con dos conjuntos de datos JSON, actualización completa, actualización parcial y eliminación simulada de publicaciones en [JSONPlaceholder](https://jsonplaceholder.typicode.com/). Los datos para crear publicaciones están en `datos/publicaciones.json`. El servicio devuelve respuestas de prueba: las operaciones de escritura no persisten cambios en el servidor. Para ejecutar solo los casos API:

```powershell
& ".\.venv\Scripts\python.exe" -m pytest -m api -v
```

Cada ejecución genera un reporte HTML en `reports/reporte.html` y registra los resultados en `logs/ejecucion.log`. Si falla una prueba UI, guarda la captura en `screenshots/` y la adjunta al reporte. Al volver a ejecutar las pruebas, estos archivos se actualizan.

## Demostraciones de captura ante fallos

Los dos casos de `demostraciones/test_captura_fallo.py` provocan fallos a propósito: uno busca un producto que no existe y el otro espera una cantidad incorrecta en el carrito. Están fuera de la carpeta `tests/`, así que no se incluyen en los 14 casos habituales. Al ejecutarlos se esperan dos resultados `FAILED`; cada uno genera su captura en `screenshots/` y ambas se adjuntan a un reporte separado.

Ejecutalo desde PowerShell en la carpeta principal del proyecto:

```powershell
& ".\.venv\Scripts\python.exe" -m pytest demostraciones/test_captura_fallo.py -v -o "addopts=-ra" --html=reports/reporte_fallo_demo.html --self-contained-html
```

Es normal que este comando termine con dos pruebas fallidas: son demostraciones de la captura. Para regenerar el reporte normal con los casos del proyecto, ejecutá nuevamente `& ".\.venv\Scripts\python.exe" -m pytest -v`.
