# Proyecto Final - QA Automation Framework 

Framework de automatización de pruebas End-to-End (UI) e integración (API REST) desarrollado en **Python**, implementado bajo el patrón de diseño **Page Object Model (POM)** con **Selenium WebDriver** y **Pytest**.

## Arquitectura del Proyecto

```text
proyecto-final-automation-testing-leonardo-zurias/
├── data/
│   └── usuarios.json           # Datos de prueba externos (válidos y negativos)
├── logs/
│   └── execution.log           # Registro detallado de ejecución (generado al correr tests)
├── pages/
│   ├── base_page.py            # Clase base con esperas explícitas y métodos reutilizables
│   ├── login_page.py           # Page Object de inicio de sesión
│   ├── inventory_page.py       # Page Object del catálogo de productos
│   └── cart_page.py            # Page Object del carrito de compras
├── reports/
│   └── reporte.html            # Reporte HTML autocontenido (generado con pytest-html)
├── screenshots/                # Capturas automáticas ante fallos en ejecución UI
├── tests/
│   ├── api/
│   │   └── test_api_users.py   # Pruebas de integración REST (GET, POST, DELETE)
│   └── ui/
│       ├── test_login.py       # Login exitoso y casos negativos parametrizados
│       ├── test_inventory.py   # Validación de catálogo, precios y controles de UI
│       └── test_carrito.py     # Flujo de agregado y verificación en carrito
├── utils/
│   └── logger.py               # Configuración centralizada de logging (consola + archivo)
├── conftest.py                 # Fixtures de WebDriver (Firefox) y hook de screenshots
├── pytest.ini                  # Configuración global, marcadores y salida de reportes
└── requirements.txt            # Dependencias del proyecto