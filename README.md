# Inventario XP — Sistema de Control de Inventario con Extreme Programming e IA

Sistema de escritorio moderno, intuitivo y desacoplado para el control de inventario de pequeños negocios, desarrollado aplicando rigurosamente las prácticas de **Extreme Programming (XP)**, **Desarrollo Guiado por Pruebas (TDD)** y asistencia de **Inteligencia Artificial** en **Google Antigravity**.

---

## 👥 Integrantes del Proyecto

- **Albert Reyes** (`albertreyes@gmail.com`) — Integrante 1 (Driver inicial / Navigator cruzado)
- **Victor Manuel** (`victormanuel@gmail.com`) — Integrante 2 (Navigator inicial / Driver cruzado)

---

## 📌 Problemática

Los pequeños negocios que administran sus existencias mediante cuadernos o archivos manuales sufren inconsistencias en el stock, errores humanos en registros de entradas/salidas, falta de alertas ante mercancía agotada y pérdidas de información.

## 💡 Solución

**Inventario XP** proporciona una aplicación de escritorio estructurada en capas, con validaciones estrictas en la lógica de negocio, persistencia segura en formato JSON, alertas visuales de stock bajo y una interfaz gráfica construida con Tkinter y ttk.

---

## 🚀 Metodología Extreme Programming (XP) y Buenas Prácticas

El proyecto fue desarrollado implementando las disciplinas fundamentales de XP:

1. **Programación en Parejas (Pair Programming):** Trabajo continuo en binomios, alternando los roles de **Driver** (quien codifica activamente) y **Navigator** (quien revisa, anticipa casos límite y valida diseño).
2. **Desarrollo Guiado por Pruebas (TDD):** Implementación bajo el estricto ciclo:
   - 🔴 **RED:** Escribir primero una prueba automatizada que falle demostrando la necesidad de la funcionalidad.
   - 🟢 **GREEN:** Escribir la solución mínima necesaria para aprobar la prueba.
   - 🔵 **REFACTOR:** Mejorar la legibilidad, eliminar duplicación y optimizar la arquitectura sin romper ninguna prueba existente.
3. **Diseño Simple y Desacoplado:** La lógica de inventario (`inventario.py`) no depende de la interfaz de usuario ni de bibliotecas gráficas.
4. **Integración Continua (CI):** Ejecución automática de pruebas con Pytest en cada push y pull request mediante **GitHub Actions**.
5. **Control de Versiones y Pull Requests:** Ramas de desarrollo de corta duración, revisiones cruzadas de código e historial de commits claro y semántico.
6. **Uso Responsable de Inteligencia Artificial:** Registro y bitácora de prompts, sugerencias y decisiones humanas tomadas en Google Antigravity.

---

## 🛠️ Tecnologías Utilizadas

- **Lenguaje:** Python 3.12+
- **Interfaz Gráfica:** Tkinter y `tkinter.ttk` (componentes nativos)
- **Pruebas Automatizadas:** Pytest
- **Persistencia de Datos:** JSON (biblioteca estándar `json` y `pathlib`)
- **Control de Versiones:** Git y GitHub
- **Integración Continua:** GitHub Actions (`ubuntu-latest`, Python 3.12)
- **Entorno de Asistencia de IA:** Google Antigravity

---

## 📋 Funcionalidades Principales

- **F01. Registro de productos:** Nombre único y cantidad inicial entera ($\ge 0$).
- **F02. Consulta de existencias:** Visualización completa con estados: Disponible, Stock Bajo y Agotado.
- **F03. Búsqueda de productos:** Filtrado dinámico insensible a mayúsculas/minúsculas.
- **F04. Entrada de mercancía:** Incremento de unidades con valores enteros positivos.
- **F05. Salida de mercancía:** Retiro de unidades con protección contra stock negativo.
- **F06. Eliminación de productos:** Borrado seguro con confirmación explícita del usuario.
- **F07. Alerta de stock bajo:** Detección visual automática cuando el stock es inferior a 5 unidades.
- **F08. Validaciones robustas:** Protección contra números negativos, decimales, nombres vacíos y productos inexistentes.
- **F09. Persistencia local:** Carga y almacenamiento en `datos/inventario.json`, con protección ante archivos corruptos.
- **F10. Indicadores clave:** Tarjetas con total de productos, total de unidades y productos en stock bajo.

---

## 📂 Estructura del Proyecto

```
inventario-xp/
├── inventario.py              # Lógica de negocio pura (Clase Inventario)
├── almacenamiento.py          # Gestión y validación de archivos JSON
├── interfaz.py                # Interfaz gráfica de usuario con Tkinter/ttk
├── requirements.txt           # Dependencias de testing (pytest)
├── README.md                  # Documentación principal
├── .gitignore                 # Exclusiones de control de versiones
├── tests/
│   ├── test_inventario.py     # Pruebas unitarias de la lógica del inventario
│   └── test_almacenamiento.py # Pruebas unitarias de persistencia con tmp_path
├── docs/                      # Documentación académica y evidencias XP
│   ├── planificacion.md
│   ├── historias_usuario.md
│   ├── roles.md
│   ├── registro_ia.md
│   ├── progreso.md
│   ├── guion_video.md
│   └── evidencias_requeridas.md
├── evidencias/                # Evidencias del video y capturas reales
│   └── README.md
├── datos/
│   └── inventario.json        # Almacenamiento local del inventario
└── .github/
    └── workflows/
        └── pruebas.yml        # Pipeline de GitHub Actions
```

---

## ⚙️ Instalación y Configuración

### 1. Clonar el Repositorio

```bash
git clone https://github.com/legacyxym-ui/inventarioxp.git
cd inventarioxp
```

### 2. Crear y Activar el Entorno Virtual

En Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En Linux / macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

---

## 🧪 Ejecución de Pruebas Automatizadas

Para ejecutar la suite completa de pruebas con salida detallada:

```bash
python -m pytest -v
```

---

## 🖥️ Ejecución de la Aplicación

Para iniciar la interfaz gráfica de usuario:

```bash
python interfaz.py
```

---

## ⚠️ Limitaciones Conocidas

- La aplicación está orientada a ejecución de un solo usuario en entorno local de escritorio (no multiusuario concurrentemente en red).
- Requiere un entorno gráfico con soporte para Tkinter para la visualización de la interfaz (la lógica y pruebas funcionan 100% en modo consola/CI).
