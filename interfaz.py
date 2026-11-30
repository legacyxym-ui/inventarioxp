"""
Módulo de Interfaz Gráfica — Inventario XP
Desarrollado con Tkinter y ttk bajo la metodología Extreme Programming (XP).
Completamente desacoplado de la lógica de negocio y persistencia.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from typing import Optional

from inventario import Inventario
from almacenamiento import guardar_inventario, cargar_inventario, RUTA_POR_DEFECTO


class InventarioApp:
    """
    Controlador y vista gráfica para el sistema Inventario XP.
    Presenta indicadores dinámicos, tabla con Treeview, panel de registro,
    panel de operaciones y retroalimentación de estado.
    """

    # Paleta de colores profesionales
    COLOR_PRIMARIO = "#1e3a8a"       # Azul oscuro
    COLOR_SECUNDARIO = "#2563eb"     # Azul intermedio
    COLOR_FONDO = "#f8fafc"          # Fondo claro
    COLOR_TARJETA = "#ffffff"        # Blanco para tarjetas
    COLOR_TEXTO = "#0f172a"          # Texto principal oscuro
    COLOR_TEXTO_MUTED = "#64748b"    # Texto secundario
    COLOR_EXITO = "#16a34a"          # Verde
    COLOR_ALERTA = "#d97706"         # Naranja / Ámbar
    COLOR_ERROR = "#dc2626"          # Rojo

    def __init__(self, root: tk.Tk, ruta_datos: Optional[Path] = None) -> None:
        self.root = root
        self.root.title("Inventario XP — Control de Inventario con Extreme Programming")
        self.root.geometry("1100x720")
        self.root.minsize(950, 620)
        self.root.configure(bg=self.COLOR_FONDO)

        self.ruta_datos = Path(ruta_datos) if ruta_datos else RUTA_POR_DEFECTO

        # Inicialización de la lógica desacoplada y carga de datos
        self.inventario = Inventario()
        self._cargar_datos_iniciales()

        # Configuración de estilos y construcción de componentes
        self._configurar_estilos()
        self._construir_encabezado()
        self._construir_panel_indicadores()
        self._construir_cuerpo_principal()
        self._construir_barra_estado()

        # Cargar los datos en la tabla y actualizar tarjetas
        self.actualizar_vista()

    def _cargar_datos_iniciales(self) -> None:
        """Recupera los datos del archivo JSON al iniciar de forma tolerante a fallos."""
        try:
            self.inventario = cargar_inventario(self.ruta_datos)
        except Exception as e:
            messagebox.showwarning(
                "Advertencia de Almacenamiento",
                f"No se pudieron cargar los datos previos de '{self.ruta_datos}':\n{e}\n\n"
                "Se iniciará con un inventario en memoria para proteger los archivos existentes."
            )
            self.inventario = Inventario()

    def _configurar_estilos(self) -> None:
        """Configura el tema y estilos personalizados para ttk."""
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Configuración de estilos generales
        self.style.configure(".", background=self.COLOR_FONDO, font=("Segoe UI", 10))
        self.style.configure("TFrame", background=self.COLOR_FONDO)
        self.style.configure("Card.TFrame", background=self.COLOR_TARJETA, relief="flat")

        # Treeview (Tabla)
        self.style.configure(
            "Treeview",
            background="#ffffff",
            foreground=self.COLOR_TEXTO,
            rowheight=28,
            fieldbackground="#ffffff",
            font=("Segoe UI", 10)
        )
        self.style.configure(
            "Treeview.Heading",
            background="#e2e8f0",
            foreground=self.COLOR_TEXTO,
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )
        self.style.map("Treeview", background=[("selected", "#dbeafe")], foreground=[("selected", "#1e3a8a")])

        # Botones personalizados
        self.style.configure(
            "Primary.TButton",
            background=self.COLOR_PRIMARIO,
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6)
        )
        self.style.map("Primary.TButton", background=[("active", self.COLOR_SECUNDARIO)])

        self.style.configure(
            "Success.TButton",
            background=self.COLOR_EXITO,
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6)
        )
        self.style.map("Success.TButton", background=[("active", "#15803d")])

        self.style.configure(
            "Warning.TButton",
            background=self.COLOR_ALERTA,
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6)
        )
        self.style.map("Warning.TButton", background=[("active", "#b45309")])

        self.style.configure(
            "Danger.TButton",
            background=self.COLOR_ERROR,
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6)
        )
        self.style.map("Danger.TButton", background=[("active", "#b91c1c")])

    def _construir_encabezado(self) -> None:
        """Construye el encabezado superior del sistema con branding y metodología."""
        header_frame = tk.Frame(self.root, bg=self.COLOR_PRIMARIO, height=75)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        contenedor = tk.Frame(header_frame, bg=self.COLOR_PRIMARIO)
        contenedor.pack(fill="both", expand=True, padx=25, pady=10)

        lbl_titulo = tk.Label(
            contenedor,
            text="INVENTARIO XP",
            font=("Segoe UI", 18, "bold"),
            fg="#ffffff",
            bg=self.COLOR_PRIMARIO
        )
        lbl_titulo.pack(side="left", anchor="center")

        lbl_subtitulo = tk.Label(
            contenedor,
            text="  |  Sistema de Control de Inventario — Metodología Extreme Programming (XP) e IA",
            font=("Segoe UI", 10, "italic"),
            fg="#bfdbfe",
            bg=self.COLOR_PRIMARIO
        )
        lbl_subtitulo.pack(side="left", anchor="center")

    def _construir_panel_indicadores(self) -> None:
        """Construye el panel con las tres tarjetas de métricas en tiempo real."""
        panel_kpi = tk.Frame(self.root, bg=self.COLOR_FONDO)
        panel_kpi.pack(fill="x", padx=20, pady=(15, 10))

        # Tarjeta 1: Total de Productos
        self.card_total_prod, self.lbl_val_total_prod = self._crear_tarjeta_kpi(
            panel_kpi, "Total de Productos", "0", self.COLOR_PRIMARIO
        )
        self.card_total_prod.pack(side="left", fill="both", expand=True, padx=5)

        # Tarjeta 2: Total de Unidades
        self.card_total_unid, self.lbl_val_total_unid = self._crear_tarjeta_kpi(
            panel_kpi, "Total de Unidades", "0", self.COLOR_SECUNDARIO
        )
        self.card_total_unid.pack(side="left", fill="both", expand=True, padx=5)

        # Tarjeta 3: Productos con Stock Bajo
        self.card_stock_bajo, self.lbl_val_stock_bajo = self._crear_tarjeta_kpi(
            panel_kpi, "Productos Stock Bajo (< 5)", "0", self.COLOR_ALERTA
        )
        self.card_stock_bajo.pack(side="left", fill="both", expand=True, padx=5)

    def _crear_tarjeta_kpi(self, padre: tk.Widget, titulo: str, valor_inicial: str, color_borde: str):
        """Crea una tarjeta individual de métricas con estilo limpio."""
        card = tk.Frame(padre, bg=self.COLOR_TARJETA, bd=1, relief="solid", highlightthickness=0)
        
        # Borde decorativo superior
        borde_top = tk.Frame(card, bg=color_borde, height=4)
        borde_top.pack(fill="x", side="top")

        lbl_tit = tk.Label(card, text=titulo, font=("Segoe UI", 9, "bold"), fg=self.COLOR_TEXTO_MUTED, bg=self.COLOR_TARJETA)
        lbl_tit.pack(anchor="w", padx=15, pady=(10, 0))

        lbl_val = tk.Label(card, text=valor_inicial, font=("Segoe UI", 20, "bold"), fg=self.COLOR_TEXTO, bg=self.COLOR_TARJETA)
        lbl_val.pack(anchor="w", padx=15, pady=(0, 10))

        return card, lbl_val

    def _construir_cuerpo_principal(self) -> None:
        """Construye la división entre el panel lateral (registro y operaciones) y la tabla."""
        cuerpo = tk.Frame(self.root, bg=self.COLOR_FONDO)
        cuerpo.pack(fill="both", expand=True, padx=20, pady=5)

        # Panel Izquierdo: Formularios (Registro y Operaciones)
        panel_izq = tk.Frame(cuerpo, bg=self.COLOR_FONDO, width=330)
        panel_izq.pack(side="left", fill="y", padx=(0, 15))
        panel_izq.pack_propagate(False)

        self._construir_formulario_registro(panel_izq)
        self._construir_panel_operaciones(panel_izq)

        # Panel Derecho: Búsqueda y Tabla Treeview
        panel_der = tk.Frame(cuerpo, bg=self.COLOR_FONDO)
        panel_der.pack(side="right", fill="both", expand=True)

        self._construir_panel_busqueda(panel_der)
        self._construir_tabla_productos(panel_der)

    def _construir_formulario_registro(self, padre: tk.Widget) -> None:
        """Construye el formulario para registrar nuevos productos."""
        frame = tk.LabelFrame(
            padre,
            text=" Registrar Nuevo Producto ",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_TARJETA,
            fg=self.COLOR_PRIMARIO,
            padx=15,
            pady=12,
            relief="solid",
            bd=1
        )
        frame.pack(fill="x", pady=(0, 15))

        tk.Label(frame, text="Nombre del producto:", font=("Segoe UI", 9), bg=self.COLOR_TARJETA).pack(anchor="w")
        self.txt_reg_nombre = ttk.Entry(frame, font=("Segoe UI", 10))
        self.txt_reg_nombre.pack(fill="x", pady=(2, 8))

        tk.Label(frame, text="Cantidad inicial:", font=("Segoe UI", 9), bg=self.COLOR_TARJETA).pack(anchor="w")
        self.txt_reg_cantidad = ttk.Entry(frame, font=("Segoe UI", 10))
        self.txt_reg_cantidad.pack(fill="x", pady=(2, 12))

        btn_registrar = ttk.Button(
            frame,
            text="➕ Registrar Producto",
            style="Primary.TButton",
            command=self.accion_registrar_producto
        )
        btn_registrar.pack(fill="x")

    def _construir_panel_operaciones(self) -> None:
        pass  # Reemplazado abajo en su ubicación dentro del panel izquierdo

    def _construir_panel_operaciones(self, padre: tk.Widget) -> None:
        """Construye el panel para movimientos de mercancía (Entrada / Salida / Borrar / Guardar)."""
        frame = tk.LabelFrame(
            padre,
            text=" Movimientos de Inventario ",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_TARJETA,
            fg=self.COLOR_PRIMARIO,
            padx=15,
            pady=12,
            relief="solid",
            bd=1
        )
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="Seleccione un producto en la tabla y defina la cantidad:",
            font=("Segoe UI", 8),
            fg=self.COLOR_TEXTO_MUTED,
            bg=self.COLOR_TARJETA,
            wraplength=280,
            justify="left"
        ).pack(anchor="w", pady=(0, 6))

        tk.Label(frame, text="Cantidad del movimiento:", font=("Segoe UI", 9), bg=self.COLOR_TARJETA).pack(anchor="w")
        self.txt_mov_cantidad = ttk.Entry(frame, font=("Segoe UI", 10))
        self.txt_mov_cantidad.pack(fill="x", pady=(2, 10))

        btn_entrada = ttk.Button(
            frame,
            text="⬇️ Entrada de Mercancía",
            style="Success.TButton",
            command=self.accion_entrada
        )
        btn_entrada.pack(fill="x", pady=3)

        btn_salida = ttk.Button(
            frame,
            text="⬆️ Salida de Mercancía",
            style="Warning.TButton",
            command=self.accion_salida
        )
        btn_salida.pack(fill="x", pady=3)

        btn_eliminar = ttk.Button(
            frame,
            text="🗑️ Eliminar Producto",
            style="Danger.TButton",
            command=self.accion_eliminar
        )
        btn_eliminar.pack(fill="x", pady=(10, 3))

        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=10)

        btn_guardar = ttk.Button(
            frame,
            text="💾 Guardar Cambios en Disco",
            style="Primary.TButton",
            command=self.accion_guardar
        )
        btn_guardar.pack(fill="x")

    def _construir_panel_busqueda(self, padre: tk.Widget) -> None:
        """Construye la barra de búsqueda superior para filtrar productos."""
        frame_busqueda = tk.Frame(padre, bg=self.COLOR_FONDO)
        frame_busqueda.pack(fill="x", pady=(0, 8))

        tk.Label(frame_busqueda, text="🔍 Buscar:", font=("Segoe UI", 10, "bold"), bg=self.COLOR_FONDO).pack(side="left", padx=(0, 5))
        
        self.txt_busqueda = ttk.Entry(frame_busqueda, font=("Segoe UI", 10))
        self.txt_busqueda.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.txt_busqueda.bind("<KeyRelease>", lambda event: self.accion_buscar())

        btn_limpiar = ttk.Button(frame_busqueda, text="Limpiar", command=self.accion_limpiar_busqueda)
        btn_limpiar.pack(side="left")

    def _construir_tabla_productos(self, padre: tk.Widget) -> None:
        """Construye la tabla Treeview con scrollbars e indicadores semánticos de color."""
        frame_tabla = tk.Frame(padre, bg=self.COLOR_FONDO)
        frame_tabla.pack(fill="both", expand=True)

        columnas = ("num", "nombre", "cantidad", "estado")
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", selectmode="browse")

        self.tree.heading("num", text="#")
        self.tree.heading("nombre", text="Nombre del Producto")
        self.tree.heading("cantidad", text="Existencias")
        self.tree.heading("estado", text="Estado de Stock")

        self.tree.column("num", width=45, minwidth=40, anchor="center")
        self.tree.column("nombre", width=340, minwidth=200, anchor="w")
        self.tree.column("cantidad", width=110, minwidth=90, anchor="center")
        self.tree.column("estado", width=140, minwidth=120, anchor="center")

        scrollbar_y = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar_y.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar_y.pack(side="right", fill="y")

        # Configuración de etiquetas semánticas de color en la tabla
        self.tree.tag_configure("tag_disponible", foreground="#15803d")   # Verde oscuro
        self.tree.tag_configure("tag_stock_bajo", foreground="#b45309", background="#fffbeb")  # Naranja / Fondo crema
        self.tree.tag_configure("tag_agotado", foreground="#b91c1c", background="#fef2f2")     # Rojo / Fondo rosa tenue

    def _construir_barra_estado(self) -> None:
        """Construye la barra inferior de retroalimentación de mensajes y estado."""
        self.status_bar = tk.Frame(self.root, bg="#e2e8f0", height=28)
        self.status_bar.pack(fill="x", side="bottom")
        self.status_bar.pack_propagate(False)

        self.lbl_status = tk.Label(
            self.status_bar,
            text=f"Sistema listo. Almacenamiento conectado: '{self.ruta_datos}'",
            font=("Segoe UI", 9),
            bg="#e2e8f0",
            fg=self.COLOR_TEXTO
        )
        self.lbl_status.pack(side="left", padx=15)

    def set_mensaje(self, mensaje: str, tipo: str = "info") -> None:
        """Actualiza el mensaje y color de la barra inferior (info, exito, alerta, error)."""
        colores = {
            "info": (self.COLOR_TEXTO, "#e2e8f0"),
            "exito": ("#ffffff", self.COLOR_EXITO),
            "alerta": ("#ffffff", self.COLOR_ALERTA),
            "error": ("#ffffff", self.COLOR_ERROR),
        }
        fg, bg = colores.get(tipo, (self.COLOR_TEXTO, "#e2e8f0"))
        self.status_bar.configure(bg=bg)
        self.lbl_status.configure(text=mensaje, fg=fg, bg=bg)

    # -------------------------------------------------------------
    # Acciones de Negocio y Eventos de Usuario
    # -------------------------------------------------------------

    def actualizar_vista(self, lista_productos: Optional[list] = None) -> None:
        """Refresca la tabla y las tarjetas de indicadores con los datos actuales."""
        # Limpiar tabla
        for fila in self.tree.get_children():
            self.tree.delete(fila)

        # Si no se pasó lista filtrada, obtener todos
        productos = lista_productos if lista_productos is not None else self.inventario.obtener_productos()

        for idx, prod in enumerate(productos, start=1):
            estado = prod["estado"]
            tag = "tag_disponible"
            if estado == self.inventario.ESTADO_AGOTADO:
                tag = "tag_agotado"
            elif estado == self.inventario.ESTADO_STOCK_BAJO:
                tag = "tag_stock_bajo"

            self.tree.insert(
                "",
                "end",
                values=(idx, prod["nombre"], prod["cantidad"], estado),
                tags=(tag,)
            )

        # Actualizar indicadores KPI
        self.lbl_val_total_prod.configure(text=str(self.inventario.total_productos()))
        self.lbl_val_total_unid.configure(text=str(self.inventario.total_unidades()))
        self.lbl_val_stock_bajo.configure(text=str(self.inventario.total_stock_bajo()))

    def _obtener_producto_seleccionado(self) -> Optional[str]:
        """Obtiene el nombre del producto seleccionado en el Treeview."""
        seleccion = self.tree.selection()
        if not seleccion:
            self.set_mensaje("Por favor, seleccione un producto de la tabla.", "alerta")
            messagebox.showinfo("Selección requerida", "Debe seleccionar un producto en la tabla para esta operación.")
            return None
        valores = self.tree.item(seleccion[0], "values")
        return valores[1]  # Columna nombre

    def _parsear_entero(self, valor_str: str, campo: str) -> Optional[int]:
        """Convierte una cadena a entero con validación estricta de tipo."""
        val = valor_str.strip()
        if not val.isdigit():
            self.set_mensaje(f"El valor de '{campo}' debe ser un número entero válido.", "error")
            messagebox.showerror("Error de Validación", f"El campo '{campo}' debe ser un número entero (sin decimales ni letras).")
            return None
        return int(val)

    def accion_registrar_producto(self) -> None:
        """Manejador para registrar un producto nuevo."""
        nombre = self.txt_reg_nombre.get()
        cant_str = self.txt_reg_cantidad.get()

        cantidad = self._parsear_entero(cant_str, "Cantidad inicial")
        if cantidad is None:
            return

        try:
            self.inventario.agregar_producto(nombre, cantidad)
            self.actualizar_vista()
            self.txt_reg_nombre.delete(0, "end")
            self.txt_reg_cantidad.delete(0, "end")
            self.set_mensaje(f"Producto '{nombre.strip()}' registrado con éxito con {cantidad} unidades.", "exito")
        except ValueError as e:
            self.set_mensaje(str(e), "error")
            messagebox.showerror("Error al registrar", str(e))

    def accion_entrada(self) -> None:
        """Manejador para incrementar existencias."""
        nombre = self._obtener_producto_seleccionado()
        if not nombre:
            return

        cant_str = self.txt_mov_cantidad.get()
        cantidad = self._parsear_entero(cant_str, "Cantidad de entrada")
        if cantidad is None:
            return

        try:
            self.inventario.registrar_entrada(nombre, cantidad)
            self.actualizar_vista()
            self.txt_mov_cantidad.delete(0, "end")
            nuevo_stock = self.inventario.obtener_stock(nombre)
            self.set_mensaje(f"Entrada exitosa: Se agregaron {cantidad} unidades a '{nombre}'. Stock actual: {nuevo_stock}.", "exito")
        except (ValueError, KeyError, TypeError) as e:
            self.set_mensaje(str(e), "error")
            messagebox.showerror("Error en entrada", str(e))

    def accion_salida(self) -> None:
        """Manejador para descontar existencias con protección de stock."""
        nombre = self._obtener_producto_seleccionado()
        if not nombre:
            return

        cant_str = self.txt_mov_cantidad.get()
        cantidad = self._parsear_entero(cant_str, "Cantidad de salida")
        if cantidad is None:
            return

        try:
            self.inventario.registrar_salida(nombre, cantidad)
            self.actualizar_vista()
            self.txt_mov_cantidad.delete(0, "end")
            nuevo_stock = self.inventario.obtener_stock(nombre)
            self.set_mensaje(f"Salida exitosa: Se retiraron {cantidad} unidades de '{nombre}'. Stock actual: {nuevo_stock}.", "exito")
        except ValueError as e:
            self.set_mensaje(f"Operación rechazada: {e}", "error")
            messagebox.showerror("Stock insuficiente / Operación rechazada", str(e))
        except (KeyError, TypeError) as e:
            self.set_mensaje(str(e), "error")
            messagebox.showerror("Error en salida", str(e))

    def accion_eliminar(self) -> None:
        """Manejador para eliminar productos con confirmación previa."""
        nombre = self._obtener_producto_seleccionado()
        if not nombre:
            return

        confirmado = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Está seguro de que desea eliminar el producto '{nombre}' del inventario?\nEsta acción no se puede deshacer.",
            icon="warning"
        )
        if not confirmado:
            self.set_mensaje("Eliminación cancelada por el usuario.", "info")
            return

        try:
            self.inventario.eliminar_producto(nombre)
            self.actualizar_vista()
            self.set_mensaje(f"Producto '{nombre}' eliminado correctamente del inventario.", "exito")
        except KeyError as e:
            self.set_mensaje(str(e), "error")
            messagebox.showerror("Error al eliminar", str(e))

    def accion_buscar(self) -> None:
        """Filtra los productos mostrados en la tabla según el término ingresado."""
        termino = self.txt_busqueda.get()
        if not termino.strip():
            self.actualizar_vista()
            self.set_mensaje("Mostrando todos los productos.", "info")
            return

        coincidencias = self.inventario.buscar_productos(termino)
        self.actualizar_vista(coincidencias)
        self.set_mensaje(f"Búsqueda: {len(coincidencias)} producto(s) encontrado(s) para '{termino}'.", "info")

    def accion_limpiar_busqueda(self) -> None:
        """Limpia el campo de búsqueda y restaura el listado completo."""
        self.txt_busqueda.delete(0, "end")
        self.actualizar_vista()
        self.set_mensaje("Filtro de búsqueda restablecido.", "info")

    def accion_guardar(self) -> None:
        """Guarda manualmente el estado actual del inventario en el archivo JSON."""
        try:
            guardar_inventario(self.ruta_datos, self.inventario)
            self.set_mensaje(f"Inventario guardado exitosamente en '{self.ruta_datos}'.", "exito")
            messagebox.showinfo("Guardado exitoso", f"El inventario se guardó correctamente en:\n{self.ruta_datos}")
        except Exception as e:
            self.set_mensaje(f"Error al guardar: {e}", "error")
            messagebox.showerror("Error al guardar", f"No se pudo guardar el archivo:\n{e}")


def main() -> None:
    """Punto de entrada principal para ejecutar la aplicación gráfica."""
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
