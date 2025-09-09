import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from productodao import ProductoDao
from producto import Producto

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lector con Pistola de Códigos")
        self.root.geometry("700x500")  # ventana principal más grande
        self.dao = ProductoDao()

        # Frame para escaneo
        scan_frame = tk.Frame(root)
        scan_frame.pack(pady=10)
        tk.Label(scan_frame, text="Escanee un código:", font=("Arial", 14)).pack(side=tk.LEFT)
        self.entry = tk.Entry(scan_frame, font=("Arial", 14))
        self.entry.pack(side=tk.LEFT, padx=10)
        self.entry.focus_set()  # foco inicial
        self.entry.bind("<Return>", self.procesar_codigo)

        # Tabla de productos
        self.tree = ttk.Treeview(root, columns=("ID", "Nombre", "Precio", "Descripción"), show="headings")
        for col in ("ID", "Nombre", "Precio", "Descripción"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(pady=10, expand=True, fill=tk.BOTH)

        # Botones (solo editar y eliminar)
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Editar Producto", command=self.editar_producto).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Eliminar Producto", command=self.eliminar_producto).pack(side=tk.LEFT, padx=5)

        self.ultimo_producto = None

    def procesar_codigo(self, event):
        codigo = self.entry.get().strip()
        self.entry.delete(0, tk.END)
        self.entry.focus_set()  # mantener siempre el foco

        if not codigo:
            messagebox.showwarning("Advertencia", "Debe ingresar un código de barras.")
            return

        id_producto = codigo
        producto = self.dao.buscar_producto(id_producto)

        if producto:
            self.ultimo_producto = producto
            self.mostrar_producto(producto)
            self.mostrar_producto_ventana(producto)
        else:
            agregar = messagebox.askyesno(
                "Producto no encontrado",
                f"El producto con código {id_producto} no está registrado.\n¿Desea agregarlo?"
            )
            if agregar:
                p = Producto()
                p.id = id_producto
                self.ultimo_producto = p
                self.agregar_producto()
            else:
                self.ultimo_producto = None

    def mostrar_producto(self, producto: Producto):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.tree.insert("", tk.END, values=(producto.id, producto.nombre, producto.precio, producto.descripcion))

    def mostrar_producto_ventana(self, producto: Producto):
        ventana = tk.Toplevel(self.root)
        ventana.title(f"Producto: {producto.nombre}")
        ventana.geometry("400x300")
        ventana.configure(bg="white")

        tk.Label(ventana, text=f"Nombre: {producto.nombre}", font=("Arial", 16), bg="white").pack(pady=10)
        tk.Label(ventana, text=f"ID: {producto.id}", font=("Arial", 14), bg="white").pack(pady=5)
        tk.Label(ventana, text=f"Precio: ${producto.precio}", font=("Arial", 20, "bold"), fg="red", bg="white").pack(pady=10)
        tk.Label(ventana, text=f"Descripción: {producto.descripcion}", font=("Arial", 14), bg="white").pack(pady=5)
        tk.Button(ventana, text="Cerrar", command=ventana.destroy).pack(pady=20)

    def agregar_producto(self):
        if self.ultimo_producto is None:
            messagebox.showwarning("Advertencia", "Primero escanee un producto.")
            return

        p = self.ultimo_producto

        # Validación de campos obligatorios
        while True:
            p.nombre = simpledialog.askstring("Nombre", "Ingrese nombre del producto:")
            if p.nombre: break
            if p.nombre is None: return messagebox.showwarning("Campo obligatorio", "Debe ingresar el nombre")

        while True:
            p.precio = simpledialog.askinteger("Precio", "Ingrese precio del producto:")
            if p.precio is not None: break
            if p.precio is None: return messagebox.showwarning("Campo obligatorio", "Debe ingresar el precio")

        while True:
            p.descripcion = simpledialog.askstring("Descripción", "Ingrese descripción del producto:")
            if p.descripcion: break
            if p.descripcion is None: return messagebox.showwarning("Campo obligatorio", "Debe ingresar la descripción")

        if self.dao.agregar_producto(p):
            messagebox.showinfo("Éxito", "Producto agregado correctamente.")
            self.mostrar_producto(p)

    def editar_producto(self):
        if not self.ultimo_producto or not self.ultimo_producto.nombre:
            messagebox.showwarning("Advertencia", "Primero escanee un producto existente.")
            return
        p = self.ultimo_producto
        p.nombre = simpledialog.askstring("Nombre", "Ingrese nuevo nombre:", initialvalue=p.nombre)
        p.precio = simpledialog.askinteger("Precio", "Ingrese nuevo precio:", initialvalue=p.precio)
        p.descripcion = simpledialog.askstring("Descripción", "Ingrese nueva descripción:", initialvalue=p.descripcion)
        if self.dao.actualizar_producto(p):
            messagebox.showinfo("Éxito", "Producto actualizado correctamente.")
            self.mostrar_producto(p)

    def eliminar_producto(self):
        if not self.ultimo_producto or not self.ultimo_producto.nombre:
            messagebox.showwarning("Advertencia", "Primero escanee un producto existente.")
            return
        if messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este producto?"):
            if self.dao.eliminar_producto(self.ultimo_producto.id):
                messagebox.showinfo("Éxito", "Producto eliminado correctamente.")
                for item in self.tree.get_children():
                    self.tree.delete(item)
                self.ultimo_producto = None

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
