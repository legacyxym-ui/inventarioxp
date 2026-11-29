# Bitácora de Registro de Interacciones con Inteligencia Artificial

Documentación auténtica de las interacciones, consultas y decisiones asistidas por Google Antigravity durante el desarrollo de Inventario XP.

---

### Registro 01 — Diagnóstico de Entorno y Planificación Inicial
- **Fecha:** 2026-11-29
- **Integrantes:** Albert Reyes y Victor Manuel
- **Fase:** Fase 1 — Planificación inicial
- **Prompt Utilizado:** "Inspecciona el entorno de trabajo y presenta el plan de implementación..."
- **Recomendación Recibida:** Realizar diagnóstico en terminal; se identificó la ausencia de Python y Git en PATH, proponiendo instalación oficial mediante `winget` y estructuración modular en 3 capas.
- **Decisión de los Estudiantes:** Aprobar instalación desde Antigravity e iniciar la división en 4 iteraciones XP con 7 historias de usuario.
- **Cambios Realizados:** Creación de `implementation_plan.md` y estructura de documentación.
- **Resultado Verificado:** Detección de `Python.Python.3.12` y `Git.Git` en winget.
- **Evidencia Asociada:** `evidencias/01_planificacion_inicial.png`

---

### Registro 02 — Configuración de Herramientas y Entorno Virtual
- **Fecha:** 2026-11-29
- **Integrantes:** Albert Reyes y Victor Manuel
- **Fase:** Fase 2 — Configuración del entorno y Git
- **Prompt Utilizado:** "1. desde antigravity, 2. Albert reyes correo albertreyes@gmail.com, Victor manuel correo victormanuel@gmail.com, 3. https://github.com/legacyxym-ui/inventarioxp"
- **Recomendación Recibida:** Instalar Python 3.12 vía winget, MinGit para evitar bloqueos por permisos administrativos, crear `.venv`, instalar `pytest` y configurar el repositorio con identidades reales.
- **Decisión de los Estudiantes:** Aplicar la configuración propuesta y vincular con origin.
- **Cambios Realizados:** Instalación de Python 3.12.10, MinGit 2.56.1, creación de `.venv`, `requirements.txt`, `.gitignore`, `README.md` y suite de docs.
- **Resultado Verificado:** `python --version` (3.12.10), `git --version` (2.56.1), `pytest --version` (9.2.0) funcionando en `.venv`.
- **Evidencia Asociada:** `evidencias/02_configuracion_entorno.png`
