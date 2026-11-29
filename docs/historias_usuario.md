# Historias de Usuario — Inventario XP

## HU01: Registrar Productos
- **Identificador:** HU01
- **Descripción:** Como usuario deseo registrar un nuevo producto indicando su nombre y existencias iniciales para incorporarlo al inventario.
- **Prioridad:** Alta
- **Responsable:** Albert Reyes (Driver) / Victor Manuel (Navigator)
- **Iteración:** Iteración 1
- **Criterios de Aceptación:**
  1. El nombre del producto no debe ser una cadena vacía ni estar compuesto solo por espacios en blanco.
  2. La cantidad inicial debe ser un número entero mayor o igual a cero.
  3. No se admiten nombres duplicados (la validación es insensible a mayúsculas y minúsculas).
  4. Los datos válidos se registran correctamente en la estructura interna de inventario.

## HU02: Consultar Productos e Indicadores
- **Identificador:** HU02
- **Descripción:** Como usuario deseo visualizar el listado de productos y los indicadores globales para conocer la situación del almacén.
- **Prioridad:** Alta
- **Responsable:** Albert Reyes (Driver) / Victor Manuel (Navigator)
- **Iteración:** Iteración 1
- **Criterios de Aceptación:**
  1. Debe mostrarse la lista con: número, nombre, cantidad y estado (Disponible, Stock Bajo, Agotado).
  2. El total de productos registrados debe coincidir exactamente con la cantidad de ítems.
  3. El total de unidades debe ser la suma aritmética de las cantidades de todos los productos.
  4. La cantidad de productos con stock bajo debe contabilizar aquellos con menos de 5 unidades.

## HU03: Registrar Entradas de Mercancía
- **Identificador:** HU03
- **Descripción:** Como usuario deseo ingresar unidades adicionales a un producto existente para registrar compras o devoluciones.
- **Prioridad:** Alta
- **Responsable:** Albert Reyes (Driver) / Victor Manuel (Navigator)
- **Iteración:** Iteración 1
- **Criterios de Aceptación:**
  1. La cantidad a ingresar debe ser un número entero estrictamente mayor que cero.
  2. Si el producto no existe, la operación debe ser rechazada con una excepción clara.
  3. Al registrar una entrada válida, el nuevo stock debe ser igual a la suma del stock anterior más la cantidad ingresada.

## HU04: Registrar Salidas de Mercancía
- **Identificador:** HU04
- **Descripción:** Como usuario deseo descontar unidades de un producto para registrar ventas o bajas de mercancía.
- **Prioridad:** Alta
- **Responsable:** Victor Manuel (Driver) / Albert Reyes (Navigator)
- **Iteración:** Iteración 2
- **Criterios de Aceptación:**
  1. La cantidad a retirar debe ser un número entero mayor a cero.
  2. El producto debe existir en el inventario.
  3. Si la cantidad solicitada supera el stock disponible, la operación se rechaza y el stock permanece intacto.
  4. Si es válida, el stock se decrementa en la cantidad exacta.

## HU05: Alertas de Stock Bajo y Agotado
- **Identificador:** HU05
- **Descripción:** Como usuario deseo identificar visualmente los productos con inventario crítico para gestionar su reposición.
- **Prioridad:** Media
- **Responsable:** Victor Manuel (Driver) / Albert Reyes (Navigator)
- **Iteración:** Iteración 2
- **Criterios de Aceptación:**
  1. Todo producto con 0 unidades debe marcarse con estado "Agotado".
  2. Todo producto con 1 a 4 unidades debe marcarse con estado "Stock Bajo".
  3. Todo producto con 5 o más unidades debe marcarse con estado "Disponible".

## HU06: Persistencia de Datos en JSON
- **Identificador:** HU06
- **Descripción:** Como usuario deseo que los datos se guarden en un archivo local al cerrar y se recuperen al abrir la aplicación.
- **Prioridad:** Alta
- **Responsable:** Victor Manuel (Driver) / Albert Reyes (Navigator)
- **Iteración:** Iteración 3
- **Criterios de Aceptación:**
  1. Los productos se guardan en `datos/inventario.json` con formato legible.
  2. Al iniciar la aplicación, los productos se leen y cargan automáticamente en memoria.
  3. Si el archivo no existe, la aplicación inicia con un inventario vacío sin emitir error fatal.
  4. Si el archivo contiene datos corruptos, se lanza una excepción controlada y no se sobrescribe silenciosamente el archivo existente.

## HU07: Buscar y Eliminar Productos
- **Identificador:** HU07
- **Descripción:** Como usuario deseo buscar productos específicos por nombre y eliminar productos dados de baja.
- **Prioridad:** Media
- **Responsable:** Victor Manuel (Driver) / Albert Reyes (Navigator)
- **Iteración:** Iteración 3
- **Criterios de Aceptación:**
  1. El filtro de búsqueda debe devolver coincidencias parciales sin distinguir mayúsculas ni minúsculas.
  2. La eliminación debe requerir confirmación explícita del usuario en la interfaz.
  3. Al eliminar un producto, desaparece del inventario y los indicadores se actualizan de inmediato.
