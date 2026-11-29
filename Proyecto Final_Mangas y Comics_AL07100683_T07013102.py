# PROYECTO FINAL: SISTEMA CRUD CON TKINTER
# Nombre del sistema: Tienda de Mangas y Comics
# Integrantes: Kenneth Israel Hernández Cepeda / Constanza Medellín Cacho

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import scrolledtext
import os


# ============================================================
#  CONFIGURACIÓN (Día 1)
# ============================================================
# Día 1: Modificamos el nombre del sistema y los colores para adaptarlos a nuestra tienda.
NOMBRE_SISTEMA = "Tienda de Mangas y Comics"
INTEGRANTES = "Kenneth Israel Hernández Cepeda (AL07100683) · Constanza Medellín Cacho (T07013102)"

FONDO = "#F8F5FF"
FONDO_GRIS = "#EDE5FF"
COLOR_TEXTO = "#29243B"
COLOR_BOTON = "#7C3AED"
COLOR_BOTON_MOUSE = "#5B21B6"
COLOR_TEXTO_BOTON = "white"
COLOR_TITULOS = "#7C3AED"

LETRA_TITULO = ("Trebuchet MS", 26, "bold")
LETRA_SUBTITULO = ("Trebuchet MS", 15, "bold")
LETRA_BOTON = ("Trebuchet MS", 13, "bold")
LETRA_NORMAL = ("Verdana", 11)

# Logo: archivo logo.png de 90 x 90 pixeles en la misma carpeta que este programa
ARCHIVO_LOGO = "logo.png"


# ============================================================
#  DATOS (Día 1)
#  Cada registro: [clave, nombre, categoría, precio, cantidad]
# ============================================================
# Día 1: Modificamos los campos de los registros y utilizamos MNG como prefijo de nuestras claves.
CLAVE = 0
NOMBRE = 1
CATEGORIA = 2
PRECIO = 3
CANTIDAD = 4

PREFIJO_CLAVE = "MNG"
# Día 1: Agregamos 8 productos iniciales a nuestra lista de inventario.

registros = [
    # MANGAS
    ["MNG001", "One Piece", "Manga", 180, 10],
    ["MNG002", "Kimetsu no Yaiba", "Manga", 160, 2],
    ["MNG003", "Jujutsu Kaisen", "Manga", 175, 0],
    ["MNG004", "Chainsaw Man", "Manga", 170, 5],
    # COMICS
    ["MNG005", "Spider-Man", "Comic", 120, 3],
    ["MNG006", "Batman", "Comic", 150, 8],
    ["MNG007", "Deadpool", "Comic", 135, 1],
    ["MNG008", "Superman", "Comic", 140, 6]
]

# ============================================================
#  FUNCIONES DE APOYO (ya están listas)
# ============================================================

def mostrar(texto):
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.insert(tk.END, texto)
    area_resultados.config(state="disabled")


def generar_clave():
    numero_mayor = 0
    for registro in registros:
        numero = int(registro[CLAVE][len(PREFIJO_CLAVE):])
        if numero > numero_mayor:
            numero_mayor = numero
    return PREFIJO_CLAVE + str(numero_mayor + 1).zfill(3)


def buscar_posicion(clave_buscada):
    for posicion in range(len(registros)):
        if registros[posicion][CLAVE] == clave_buscada.upper():
            return posicion
    return -1


def etiqueta(contenedor, texto, fila):
    tk.Label(contenedor, text=texto, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=fila, column=0, sticky="e", pady=4)


def caja_texto(contenedor, fila, ancho=25):
    caja = tk.Entry(contenedor, font=LETRA_NORMAL, width=ancho, bg="white", fg=COLOR_TEXTO,
                    insertbackground=COLOR_TEXTO, relief="solid", bd=1)
    caja.grid(row=fila, column=1, pady=4, padx=(6, 0))
    return caja


def boton(contenedor, texto, funcion, fila, columna):
    ttk.Button(contenedor, text=texto, style="Sistema.TButton", command=funcion).grid(row=fila, column=columna, pady=12, padx=6)


def nueva_ventanita(titulo):
    ventanita = tk.Toplevel(ventana)
    ventanita.title(titulo)
    ventanita.config(bg=FONDO_GRIS, padx=20, pady=20)
    ventanita.resizable(False, False)
    ventanita.grab_set()
    tk.Label(ventanita, text=titulo, font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).grid(row=0, column=0, columnspan=2, pady=(0, 12))
    return ventanita


# ============================================================
#  REGLAS DEL SISTEMA
# ============================================================

# Día 2: Programamos RS02 utilizando isdigit() e int() para validar que los datos sean números mayores que 0.
def es_numero_valido(texto):
    # Día 2: RS02
    return texto.isdigit() and int(texto) > 0

# Día 1: Programamos RS08 utilizando condiciones para identificar las alertas de inventario.

def texto_alerta(cantidad):
    # Día 1: RS08
    if cantidad == 0:
        return "Agotado"
    elif cantidad > 0 and cantidad <= 3:
        return "Por agotarse"
    else:
        return "Disponible"
        
# Día 3: Programamos nuestra regla propia utilizando AND para identificar los mangas con suficiente inventario.
def cumple_regla_propia(registro):
    # Día 3: RS10
    return registro[CATEGORIA] == "Manga" and registro[CANTIDAD] >= 5


# ============================================================
#  BIENVENIDA
# ============================================================

def bienvenida():
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.tag_configure("titulo", font=("Trebuchet MS", 24, "bold"), foreground=COLOR_TITULOS, justify="center")
    area_resultados.tag_configure("centro", font=LETRA_NORMAL, foreground=COLOR_TEXTO, justify="center")
    area_resultados.insert(tk.END, "\nBienvenidos a " + NOMBRE_SISTEMA + "\n\n", "titulo")
    area_resultados.insert(tk.END, "Usa el menú de la izquierda para administrar los registros.\n", "centro")
    area_resultados.config(state="disabled")


# ============================================================
#  IMPRIMIR (Día 1)
# ============================================================
# Día 1: Programamos RS07 y utilizamos len(), for y str() para mostrar los registros, las alertas y el total.
# Día 3: Integramos RS10 a nuestra tabla de inventario.
def imprimir():
    # Día 1: RS07 y RS08
    # Día 3: RS10
    if len(registros) == 0:
        mostrar("No hay registros.")
    else:
        texto = "CLAVE\tNOMBRE\tCATEGORIA\tPRECIO\tCANTIDAD\tALERTA\tPROMOCION\n"

        for registro in registros:
            alerta = texto_alerta(registro[CANTIDAD])

            # Evaluamos si nuestro producto cumple la regla propia.
            if cumple_regla_propia(registro):
                promocion = "Recomendado"
            else:
                promocion = "Sin promocion"

            texto = texto + registro[CLAVE] + "\t"
            texto = texto + registro[NOMBRE] + "\t"
            texto = texto + registro[CATEGORIA] + "\t"
            texto = texto + "$" + str(registro[PRECIO]) + "\t"
            texto = texto + str(registro[CANTIDAD]) + "\t"
            texto = texto + " " + alerta + "\t"
            texto = texto + promocion + "\n"

        texto = texto + "\nTotal de registros: " + str(len(registros))
        mostrar(texto)

# ============================================================
#  ALTAS (Día 2)
# ============================================================
# Día 2: Utilizamos etiquetas y cajas de texto para capturar todos los datos de nuestros productos.

def abrir_altas():
    ventanita = nueva_ventanita("Altas")

    clave_nueva = generar_clave()

    etiqueta(ventanita, "Clave:", 1)
    tk.Label(ventanita, text=clave_nueva, font=LETRA_NORMAL,
             bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=1, column=1, sticky="w", pady=4, padx=(6, 0))

    etiqueta(ventanita, "Nombre:", 2)
    caja_nombre = caja_texto(ventanita, 2)

    etiqueta(ventanita, "Categoría:", 3)
    caja_categoria = caja_texto(ventanita, 3)

    etiqueta(ventanita, "Precio:", 4)
    caja_precio = caja_texto(ventanita, 4)

    etiqueta(ventanita, "Cantidad:", 5)
    caja_cantidad = caja_texto(ventanita, 5)

    def guardar():
        # Día 2: RS01, RS02 y RS03
        # Utilizamos get() y strip() para leer y limpiar los datos ingresados.
        nombre = caja_nombre.get().strip()
        categoria = caja_categoria.get().strip()
        precio = caja_precio.get().strip()
        cantidad = caja_cantidad.get().strip()

        # RS01: Verificamos que todos los campos estén completos y que la clave no exista.
        if nombre == "" or categoria == "" or precio == "" or cantidad == "":
            messagebox.showerror("Error", "Llena todos los campos.", parent=ventanita)
            return

        if buscar_posicion(clave_nueva) != -1:
            messagebox.showerror("Error", "La clave ya existe.", parent=ventanita)
            return

        # RS02: Validamos que el precio y la cantidad sean números mayores que 0.
        if not es_numero_valido(precio) or not es_numero_valido(cantidad):
            messagebox.showerror("Error", "El precio y la cantidad deben ser números mayores que 0.", parent=ventanita)
            return

        # RS03: Solicitamos confirmación antes de guardar el producto.
        confirma = messagebox.askyesno("Confirmar", "¿Guardar el registro?", parent=ventanita)

        if confirma:
            # Utilizamos int() para guardar el precio y la cantidad como números.
            registros.append([clave_nueva, nombre, categoria, int(precio), int(cantidad)])
            messagebox.showinfo("Éxito", "Registro agregado correctamente.", parent=ventanita)
            mostrar("Registro agregado correctamente: " + clave_nueva)
            ventanita.destroy()
        else:
            messagebox.showinfo("Cancelado", "No se agregó el registro.", parent=ventanita)

    boton(ventanita, "Guardar", guardar, 7, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 7, 1)


# ============================================================
#  CONSULTAS (Día 2)
# ============================================================
# Día 2: Utilizamos una caja de texto para buscar productos por clave o nombre.

def abrir_consultas():
    ventanita = nueva_ventanita("Consultas")

    etiqueta(ventanita, "Clave o nombre:", 1)
    caja_busqueda = caja_texto(ventanita, 1, 25)

    def buscar():
        # Día 2: RS06
        # Utilizamos get() y strip() para leer el dato de búsqueda.
        busqueda = caja_busqueda.get().strip()

        if busqueda == "":
            messagebox.showerror("Error", "Escribe una clave o nombre.", parent=ventanita)
            return

        # Utilizamos un ciclo for para recorrer los registros y buscar coincidencias.
        resultados = []

        for registro in registros:
            coincide_clave = busqueda.upper() == registro[CLAVE].upper()
            coincide_nombre = busqueda.lower() in registro[NOMBRE].lower()

            # RS06: Se cumple si coincide la clave O coincide el nombre.
            if coincide_clave or coincide_nombre:
                resultados.append(registro)

        # Mostramos los resultados encontrados en una tabla.
        if len(resultados) == 0:
            mostrar("No hay resultados.")
        else:
            texto = "CLAVE\tNOMBRE\tCATEGORIA\tPRECIO\tCANTIDAD\tALERTA\n"

            for registro in resultados:
                alerta = texto_alerta(registro[CANTIDAD])
                texto = texto + registro[CLAVE] + "\t"
                texto = texto + registro[NOMBRE] + "\t"
                texto = texto + registro[CATEGORIA] + "\t"
                texto = texto + "$" + str(registro[PRECIO]) + "\t"
                texto = texto + str(registro[CANTIDAD]) + "\t"
                texto = texto + " " + alerta + "\n"

            texto = texto + "\nTotal de resultados: " + str(len(resultados))
            mostrar(texto)

    boton(ventanita, "Buscar", buscar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  BAJAS (Día 3)
# ============================================================

# Día 3: Programamos la baja de productos utilizando buscar_posicion(), askyesno() y del.
def abrir_bajas():
    ventanita = nueva_ventanita("Bajas")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    def eliminar():
        # Día 3: RS04
        clave = caja_clave.get().strip()

        # Verificamos que la clave exista.
        posicion = buscar_posicion(clave)

        if posicion == -1:
            messagebox.showerror("Error", "Ese registro no existe.", parent=ventanita)
            return

        # Solicitamos confirmación antes de eliminar el producto.
        confirma = messagebox.askyesno("Confirmar", "¿Deseas eliminar este producto?", parent=ventanita)

        if confirma:
            # Utilizamos del para eliminar el registro de nuestra lista.
            del registros[posicion]
            messagebox.showinfo("Éxito", "Producto eliminado correctamente.", parent=ventanita)
            mostrar("Producto eliminado correctamente: " + clave.upper())
            ventanita.destroy()
        else:
            messagebox.showinfo("Cancelado", "No se eliminó el producto.", parent=ventanita)

    boton(ventanita, "Eliminar", eliminar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  CAMBIOS (Día 3)
# ============================================================

# Día 3: Creamos un submenú para seleccionar qué dato de nuestros productos queremos modificar.
def abrir_cambios():
    ventanita = nueva_ventanita("Cambios")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    campo_elegido = tk.IntVar(value=NOMBRE)

    opciones = [
        ("Nombre", NOMBRE),
        ("Categoría", CATEGORIA),
        ("Precio", PRECIO),
        ("Cantidad", CANTIDAD)
    ]

    fila = 2
    for texto_opcion, numero_campo in opciones:
        tk.Radiobutton(
            ventanita,
            text=texto_opcion,
            variable=campo_elegido,
            value=numero_campo,
            font=LETRA_NORMAL,
            bg=FONDO_GRIS,
            fg=COLOR_TEXTO,
            selectcolor="white",
            activebackground=FONDO_GRIS
        ).grid(row=fila, column=0, columnspan=2, sticky="w", padx=40)

        fila = fila + 1

    etiqueta(ventanita, "Nuevo valor:", 7)
    caja_nuevo = caja_texto(ventanita, 7, 20)

    def guardar_cambio():
        # Día 3: RS05
        # Utilizamos get() y strip() para leer los datos ingresados.
        clave = caja_clave.get().strip()
        nuevo_valor = caja_nuevo.get().strip()
        campo = campo_elegido.get()

        # RS05: Verificamos que la clave exista.
        posicion = buscar_posicion(clave)

        if posicion == -1:
            messagebox.showerror("Error", "Ese registro no existe.", parent=ventanita)
            return

        # RS05: Verificamos que el nuevo valor no esté vacío.
        if nuevo_valor == "":
            messagebox.showerror("Error", "Escribe el nuevo valor.", parent=ventanita)
            return

        # Validamos los datos según el campo seleccionado.
        if campo == NOMBRE:
            registros[posicion][NOMBRE] = nuevo_valor

        elif campo == CATEGORIA:
            if nuevo_valor.lower() not in ["manga", "comic"]:
                messagebox.showerror("Error", "La categoría debe ser Manga o Comic.", parent=ventanita)
                return

            registros[posicion][CATEGORIA] = nuevo_valor.capitalize()

        elif campo == PRECIO:
            if not es_numero_valido(nuevo_valor):
                messagebox.showerror("Error", "El precio debe ser un número mayor que 0.", parent=ventanita)
                return

            registros[posicion][PRECIO] = int(nuevo_valor)

        elif campo == CANTIDAD:
            # Validamos que la cantidad sea un número entero mayor que 0.
            if not es_numero_valido(nuevo_valor):
                messagebox.showerror("Error", "La cantidad debe ser un número mayor que 0.", parent=ventanita)
                return

            registros[posicion][CANTIDAD] = int(nuevo_valor)

        messagebox.showinfo("Éxito", "El producto se modificó correctamente.", parent=ventanita)
        mostrar("Producto actualizado correctamente: " + clave.upper())
        ventanita.destroy()

    boton(ventanita, "Guardar", guardar_cambio, 8, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 8, 1)


# ============================================================
#  SALIR (Día 3)
# ============================================================

# Día 3: Programamos la salida utilizando askyesno() para confirmar antes de cerrar el sistema.
def salir():
    # Día 3: RS09
    confirma = messagebox.askyesno("Salir", "¿Seguro que quieres salir?")

    if confirma:
        ventana.destroy()

# ============================================================
#  VENTANA PRINCIPAL (ya está lista)
# ============================================================

ventana = tk.Tk()
ventana.title(NOMBRE_SISTEMA)
ventana.geometry("1100x650")
ventana.config(bg=FONDO)

estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Sistema.TButton", font=LETRA_BOTON, background=COLOR_BOTON, foreground=COLOR_TEXTO_BOTON,
                 borderwidth=0, focuscolor=COLOR_BOTON, padding=(16, 8))
estilo.map("Sistema.TButton", background=[("active", COLOR_BOTON_MOUSE)])

encabezado = tk.Frame(ventana, bg=FONDO)
encabezado.pack(pady=15)

if os.path.exists(ARCHIVO_LOGO):
    imagen_logo = tk.PhotoImage(file=ARCHIVO_LOGO)
    ventana.iconphoto(False, imagen_logo)
    tk.Label(encabezado, image=imagen_logo, bg=FONDO).pack(side="left", padx=10)

tk.Label(encabezado, text=NOMBRE_SISTEMA, font=LETRA_TITULO, bg=FONDO, fg=COLOR_TITULOS).pack(side="left")

cuerpo = tk.Frame(ventana, bg=FONDO)
cuerpo.pack(fill="both", expand=True, padx=20)

menu = tk.Frame(cuerpo, bg=FONDO_GRIS, padx=15, pady=15)
menu.pack(side="left", fill="y")
tk.Label(menu, text="MENÚ", font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).pack(pady=(0, 10))

botones = [
    ("Altas", abrir_altas),
    ("Bajas", abrir_bajas),
    ("Cambios", abrir_cambios),
    ("Consultas", abrir_consultas),
    ("Imprimir", imprimir),
    ("Salir", salir),
]
for texto_boton, funcion in botones:
    ttk.Button(menu, text=texto_boton, style="Sistema.TButton", width=12, command=funcion).pack(pady=6)

area_resultados = scrolledtext.ScrolledText(cuerpo, font=LETRA_NORMAL, bg=FONDO, fg=COLOR_TEXTO, wrap="none",
                                            tabs=(80, 290, 400, 480, 550, 680), padx=10, pady=10)
area_resultados.pack(side="left", fill="both", expand=True, padx=(15, 0))

tk.Label(ventana, text=INTEGRANTES, font=("Verdana", 10), bg=FONDO, fg="gray").pack(pady=10)

bienvenida()
ventana.mainloop()
