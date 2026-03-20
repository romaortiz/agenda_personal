import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

# Lista donde se almacenan los eventos
eventos = []

# Función para agregar evento
def agregar_evento():
    fecha = date_entry.get()
    hora = hora_entry.get()
    descripcion = descripcion_entry.get()

    if fecha == "" or hora == "" or descripcion == "":
        messagebox.showwarning("Campos vacíos", "Por favor completa todos los campos")
        return

    # Insertar en la tabla
    tree.insert("", "end", values=(fecha, hora, descripcion))

    # Limpiar campos
    hora_entry.delete(0, tk.END)
    descripcion_entry.delete(0, tk.END)

# Función para eliminar evento
def eliminar_evento():
    seleccionado = tree.selection()
    if not seleccionado:
        messagebox.showwarning("Selección vacía", "Selecciona un evento para eliminar")
        return

    confirmar = messagebox.askyesno("Confirmar", "¿Deseas eliminar este evento?")
    if confirmar:
        tree.delete(seleccionado)

# Crear ventana principal
root = tk.Tk()
root.title("Agenda Personal")
root.geometry("600x400")

# ===== Frame de lista =====
frame_lista = tk.Frame(root)
frame_lista.pack(pady=10)

# Treeview (tabla)
tree = ttk.Treeview(frame_lista, columns=("Fecha", "Hora", "Descripción"), show="headings")
tree.heading("Fecha", text="Fecha")
tree.heading("Hora", text="Hora")
tree.heading("Descripción", text="Descripción")

tree.column("Fecha", width=100)
tree.column("Hora", width=80)
tree.column("Descripción", width=300)

tree.pack()

# ===== Frame de entrada =====
frame_entrada = tk.Frame(root)
frame_entrada.pack(pady=10)

# Fecha
tk.Label(frame_entrada, text="Fecha:").grid(row=0, column=0, padx=5, pady=5)
date_entry = DateEntry(frame_entrada, width=12, background='darkblue',
                       foreground='white', borderwidth=2)
date_entry.grid(row=0, column=1, padx=5, pady=5)

# Hora
tk.Label(frame_entrada, text="Hora:").grid(row=1, column=0, padx=5, pady=5)
hora_entry = tk.Entry(frame_entrada)
hora_entry.grid(row=1, column=1, padx=5, pady=5)

# Descripción
tk.Label(frame_entrada, text="Descripción:").grid(row=2, column=0, padx=5, pady=5)
descripcion_entry = tk.Entry(frame_entrada, width=30)
descripcion_entry.grid(row=2, column=1, padx=5, pady=5)

# ===== Frame de botones =====
frame_botones = tk.Frame(root)
frame_botones.pack(pady=10)

btn_agregar = tk.Button(frame_botones, text="Agregar Evento", command=agregar_evento)
btn_agregar.grid(row=0, column=0, padx=10)

btn_eliminar = tk.Button(frame_botones, text="Eliminar Evento Seleccionado", command=eliminar_evento)
btn_eliminar.grid(row=0, column=1, padx=10)

btn_salir = tk.Button(frame_botones, text="Salir", command=root.quit)
btn_salir.grid(row=0, column=2, padx=10)

# Ejecutar app
root.mainloop()