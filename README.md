# Framework de automatización de pruebas

Proyecto final de automatización de pruebas UI y API con Python. La base se organiza para usar Pytest, Selenium WebDriver, Requests y el patrón Page Object Model (POM), con SauceDemo como sitio objetivo.

## Tecnologías previstas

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

```bash
python -m venv .venv
```

Activá el entorno virtual y luego instalá las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución

```bash
pytest
```

Los primeros casos UI verifican el inicio de sesión del usuario estándar, el rechazo del usuario bloqueado y el rechazo de una clave incorrecta en SauceDemo. Para ejecutarlos necesitás Google Chrome instalado:

```bash
python -m pytest -m ui
```

Las pruebas API, los demás casos UI, los datos externos y los reportes se incorporarán en las siguientes etapas.

