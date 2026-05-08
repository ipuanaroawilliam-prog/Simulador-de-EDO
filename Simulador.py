import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox

# =========================================================
# FUNCIONES MATEMÁTICAS
# =========================================================

def enfriamiento(T0, Tamb, k, t):
    return Tamb + (T0 - Tamb) * np.exp(-k * t)

def crecimiento(P0, k, t):
    return P0 * np.exp(k * t)

# =========================================================
# ACTUALIZAR CAMPOS
# =========================================================

def actualizar_campos(event=None):

    modelo = combo_modelo.get()

    for widget in frame_campos.winfo_children():
        widget.destroy()

    global entradas
    entradas = {}

    # -----------------------------------------------------

    if modelo == "Ley de Enfriamiento":

        crear_campo("Temperatura Inicial (T0)", "T0")
        crear_campo("Temperatura Ambiente", "Tamb")
        crear_campo("Constante k", "k")

    # -----------------------------------------------------

    elif modelo == "Crecimiento Exponencial":

        crear_campo("Población Inicial (P0)", "P0")
        crear_campo("Constante k", "k")

    # -----------------------------------------------------

    elif modelo == "Mezclas":

        crear_campo("Cantidad inicial de sal (Q0)", "Q0")
        crear_campo("Entrada de líquido (L/min)", "entrada")
        crear_campo("Concentración (g/L)", "concentracion")
        crear_campo("Salida (L/min)", "salida")
        crear_campo("Volumen del tanque", "volumen")

# =========================================================
# CREAR CAMPOS
# =========================================================

def crear_campo(texto, clave):

    frame = tk.Frame(frame_campos, bg="#1e1e1e")
    frame.pack(pady=5)

    label = tk.Label(
        frame,
        text=texto,
        font=("Arial", 11),
        bg="#1e1e1e",
        fg="white",
        width=30,
        anchor="w"
    )

    label.pack(side="left")

    entry = tk.Entry(
        frame,
        font=("Arial", 11),
        width=18
    )

    entry.pack(side="left")

    entradas[clave] = entry

# =========================================================
# SIMULAR
# =========================================================

def simular():

    try:

        modelo = combo_modelo.get()

        tiempo = float(entry_tiempo.get())

        t = np.linspace(0, tiempo, 300)

        # =================================================
        # LEY DE ENFRIAMIENTO
        # =================================================

        if modelo == "Ley de Enfriamiento":

            T0 = float(entradas["T0"].get())
            Tamb = float(entradas["Tamb"].get())
            k = float(entradas["k"].get())

            T = enfriamiento(T0, Tamb, k, t)

            # Temperatura a 20 min
            T20 = Tamb + (T0 - Tamb) * np.exp(-k * 20)

            ecuacion = f"dT/dt = -{k}(T - {Tamb})"

            funcion = (
                f"T(t) = {Tamb} + ({T0} - {Tamb})e^(-{k}t)"
            )

            resultados = f"""
a) ECUACIÓN DIFERENCIAL:

{ecuacion}


b) FUNCIÓN DE TEMPERATURA:

{funcion}


c) TEMPERATURA A LOS 20 MINUTOS:

T(20) = {T20:.2f} °C


d) GRÁFICA:

La gráfica muestra cómo la temperatura
disminuye con el tiempo hasta acercarse
a la temperatura ambiente.
"""

            cuadro_resultados.delete("1.0", tk.END)
            cuadro_resultados.insert(tk.END, resultados)

            # GRÁFICA

            plt.figure(figsize=(8,5))

            plt.plot(t, T, linewidth=3)

            plt.title("Ley de Enfriamiento de Newton")

            plt.xlabel("Tiempo")

            plt.ylabel("Temperatura")

            plt.grid(True)

            plt.show()

        # =================================================
        # CRECIMIENTO EXPONENCIAL
        # =================================================

        elif modelo == "Crecimiento Exponencial":

            P0 = float(entradas["P0"].get())
            k = float(entradas["k"].get())

            P = crecimiento(P0, k, t)

            # Población a 6 horas
            P6 = P0 * np.exp(k * 6)

            ecuacion = f"dP/dt = {k}P"

            funcion = f"P(t) = {P0}e^({k}t)"

            resultados = f"""
a) ECUACIÓN DIFERENCIAL:

{ecuacion}


b) FUNCIÓN DE CRECIMIENTO:

{funcion}


c) POBLACIÓN DESPUÉS DE 6 HORAS:

P(6) = {P6:.2f}


d) GRÁFICA:

La gráfica representa el crecimiento
exponencial de la población.
"""

            cuadro_resultados.delete("1.0", tk.END)
            cuadro_resultados.insert(tk.END, resultados)

            # GRÁFICA

            plt.figure(figsize=(8,5))

            plt.plot(t, P, linewidth=3)

            plt.title("Crecimiento Exponencial")

            plt.xlabel("Tiempo")

            plt.ylabel("Población")

            plt.grid(True)

            plt.show()

        # =================================================
        # MEZCLAS
        # =================================================

        elif modelo == "Mezclas":

            Q0 = float(entradas["Q0"].get())

            entrada_litros = float(
                entradas["entrada"].get()
            )

            concentracion = float(
                entradas["concentracion"].get()
            )

            salida = float(
                entradas["salida"].get()
            )

            volumen = float(
                entradas["volumen"].get()
            )

            # Entrada de sal
            entrada_sal = (
                entrada_litros * concentracion
            )

            # Constante
            k = salida / volumen

            # Solución exacta
            Q = (
                (entrada_sal / k)
                +
                (Q0 - (entrada_sal / k))
                * np.exp(-k * t)
            )

            # Valor a los 10 min
            Q10 = (
                (entrada_sal / k)
                +
                (Q0 - (entrada_sal / k))
                * np.exp(-k * 10)
            )

            ecuacion = (
                f"dQ/dt = {entrada_sal} - ({salida}/{volumen})Q"
            )

            funcion = (
                f"Q(t) = ({entrada_sal}/{k:.2f}) + "
                f"({Q0} - ({entrada_sal}/{k:.2f}))e^(-{k:.2f}t)"
            )

            resultados = f"""
a) ECUACIÓN DIFERENCIAL:

{ecuacion}


b) CANTIDAD DE SAL EN CUALQUIER INSTANTE t:

{funcion}


c) CANTIDAD DE SAL DESPUÉS DE 10 MINUTOS:

Q(10) = {Q10:.2f} gramos


d) GRÁFICA:

La gráfica muestra cómo cambia
la cantidad de sal en el tanque
con el paso del tiempo.
"""

            cuadro_resultados.delete("1.0", tk.END)
            cuadro_resultados.insert(tk.END, resultados)

            # GRÁFICA

            plt.figure(figsize=(8,5))

            plt.plot(t, Q, linewidth=3)

            plt.title("Problema de Mezclas")

            plt.xlabel("Tiempo")

            plt.ylabel("Cantidad de Sal")

            plt.grid(True)

            plt.show()

    except:

        messagebox.showerror(
            "Error",
            "Por favor ingresa valores válidos"
        )

# =========================================================
# INTERFAZ
# =========================================================

ventana = tk.Tk()

ventana.title("Simulador de EDO")

ventana.geometry("850x750")

ventana.configure(bg="#1e1e1e")

# =========================================================
# TÍTULO
# =========================================================

titulo = tk.Label(
    ventana,
    text="SIMULADOR DE ECUACIONES DIFERENCIALES",
    font=("Arial", 20, "bold"),
    bg="#1e1e1e",
    fg="#00ffcc"
)

titulo.pack(pady=20)


label_modelo = tk.Label(
    ventana,
    text="Selecciona un modelo",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)

label_modelo.pack()

combo_modelo = ttk.Combobox(
    ventana,
    values=[
        "Ley de Enfriamiento",
        "Crecimiento Exponencial",
        "Mezclas"
    ],
    state="readonly",
    font=("Arial", 11),
    width=30
)

combo_modelo.pack(pady=10)

combo_modelo.current(0)

combo_modelo.bind(
    "<<ComboboxSelected>>",
    actualizar_campos
)


frame_campos = tk.Frame(
    ventana,
    bg="#1e1e1e"
)

frame_campos.pack(pady=10)



frame_tiempo = tk.Frame(
    ventana,
    bg="#1e1e1e"
)

frame_tiempo.pack(pady=10)

label_tiempo = tk.Label(
    frame_tiempo,
    text="Tiempo total para gráfica",
    font=("Arial", 11),
    bg="#1e1e1e",
    fg="white",
    width=30,
    anchor="w"
)

label_tiempo.pack(side="left")

entry_tiempo = tk.Entry(
    frame_tiempo,
    font=("Arial", 11),
    width=18
)

entry_tiempo.pack(side="left")



boton = tk.Button(
    ventana,
    text="SIMULAR",
    font=("Arial", 14, "bold"),
    bg="#00cc99",
    fg="black",
    width=20,
    height=2,
    command=simular
)

boton.pack(pady=20)



cuadro_resultados = tk.Text(
    ventana,
    width=95,
    height=20,
    font=("Arial", 11),
    bg="#2b2b2b",
    fg="white"
)

cuadro_resultados.pack(pady=20)



actualizar_campos()

ventana.mainloop()