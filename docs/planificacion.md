# Planificación del Proyecto — Inventario XP

## 1. Requerimientos Generales
El objetivo es construir un software de escritorio para control de inventario aplicando Extreme Programming (XP) asistido por Inteligencia Artificial (Antigravity).

## 2. Requerimientos Funcionales
- **RF01:** Registro de productos con nombre y cantidad entera $\ge 0$.
- **RF02:** Consulta de productos y métricas de existencias.
- **RF03:** Búsqueda case-insensitive por nombre.
- **RF04:** Entradas de mercancía con cantidades positivas.
- **RF05:** Salidas de mercancía con validación de stock disponible.
- **RF06:** Eliminación de productos con confirmación previa.
- **RF07:** Alertas automáticas para stock menor a 5 unidades.
- **RF08:** Validaciones de tipos, valores negativos, nulos y duplicados.
- **RF09:** Persistencia JSON local con tolerancia a fallos.
- **RF10:** Indicadores dinámicos en tiempo real.

## 3. Requerimientos No Funcionales
- Arquitectura desacoplada en 3 capas (Lógica, Persistencia, Presentación).
- 100% de la lógica cubierta por pruebas unitarias automatizadas con Pytest.
- Interfaz gráfica moderna y responsiva construida con Tkinter/ttk en español.

## 4. Cronograma de Iteraciones
- **Iteración 1:** Configuración, planificación, arquitectura y TDD de registro y entradas (Pair Programming Sesión 1).
- **Iteración 2:** TDD de salidas, stock bajo, búsqueda y refactorización asistida por IA (Pair Programming Sesión 2).
- **Iteración 3:** TDD de almacenamiento JSON, interfaz gráfica y pipeline de GitHub Actions.
- **Iteración 4:** Verificación integral, documentación final, recolección de evidencias y guion del video.

## 5. Distribución de Responsabilidades
- **Albert Reyes:** Driver en Iteración 1, Navigator en Iteración 2. Configuración, Registro, Entradas, CI inicial y pruebas.
- **Victor Manuel:** Navigator en Iteración 1, Driver en Iteración 2. Salidas, Refactorización, Almacenamiento, GUI y evidencias.
