# Guion Técnico del Video Tutorial — Inventario XP (16:30 min)

- **00:00–01:00. Presentación del Proyecto:** Albert Reyes y Victor Manuel presentan el objetivo de la práctica, la problemática del inventario manual y los fundamentos de Extreme Programming e IA.
- **01:00–02:00. Planificación y Objetivos:** Explicación de los requerimientos, las historias de usuario (HU01–HU07) y la división en iteraciones.
- **02:00–03:00. Herramientas y Antigravity:** Demostración del entorno de trabajo, Python 3.12, Pytest en `.venv` y Google Antigravity como copiloto de ingeniería.
- **03:00–05:00. Programación en Parejas (Pair Programming):** Sesión 1 con Albert como Driver y Victor como Navigator. Análisis de la estructura de datos (diccionario vs listas) para la clase `Inventario`.
- **05:00–08:00. Demostración de TDD (Ciclo RED-GREEN-REFACTOR):**
  - RED: Creación de `test_inventario.py` y demostración del fallo controlado por falta de implementación.
  - GREEN: Implementación mínima para superar la prueba.
  - REFACTOR: Análisis de duplicación y mejoras sin alterar el comportamiento.
- **08:00–10:00. Refactorización con IA:** Intercambio de roles (Victor Driver / Albert Navigator). Consulta a Antigravity para extraer y centralizar validaciones repetidas. Ejecución de pruebas antes y después.
- **10:00–12:00. Git y GitHub Colaborativo:** Creación de la rama `funcionalidad-salidas`, commits semánticos, subida al repositorio, apertura y revisión del Pull Request.
- **12:00–13:30. Integración Continua (CI):** Explicación del archivo `.github/workflows/pruebas.yml` y demostración de la ejecución exitosa de Pytest en GitHub Actions.
- **13:30–15:00. Demostración del Sistema Terminado:** Ejecución de `interfaz.py`. Registro de Teclado, Mouse, Monitor; simulación de entradas, salidas, rechazo de stock insuficiente, alerta visual de stock bajo y persistencia JSON.
- **15:00–16:30. Reflexión y Conclusiones:** Evaluación del impacto de XP y el uso ético y responsable de la Inteligencia Artificial en el desarrollo de software.
