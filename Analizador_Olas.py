import numpy as np
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox

def cargar_archivo():
    ruta = filedialog.askopenfilename(
        title="Selecciona un archivo de datos de olas",
        filetypes=[("Archivos de texto", "*.txt")]
    )

    if not ruta:
        return

    try:
        datos = np.loadtxt(ruta)
    except:
        messagebox.showerror("Error", "El archivo tiene un formato inválido.")
        return

    try:
        alturas = datos[:, 0]
        periodos = datos[:, 1]

        H_prom = np.mean(alturas)
        T_prom = np.mean(periodos)
        H_max = np.max(alturas)

        resultado = (
            f"\n✨ RESULTADOS DEL ANÁLISIS ✨\n\n"
            f"🔹 Altura Promedio: {H_prom:.2f} m\n"
            f"🔹 Periodo Promedio: {T_prom:.2f} s\n"
            f"🔹 Altura Máxima: {H_max:.2f} m\n"
        )

        text_result.config(state="normal")
        text_result.delete("1.0", "end")
        text_result.insert("end", resultado)
        text_result.config(state="disabled")

    except:
        messagebox.showerror("Error", "Los datos no tienen el formato esperado (2 columnas).")

# ========= INTERFAZ FULL NEÓN CYBERPUNK ===========

ventana = ttk.Window(title="💜🌙 Analizador de Olas", themename="darkly")
ventana.geometry("650x520")
ventana.configure(bg="#0b0b0d")  # negro más profundo

# Título con efecto NEÓN (simulado con colores)
header = ttk.Label(
    ventana,
    text="🌊 ANALIZADOR DE OLAS",
    font=("Segoe UI", 24, "bold"),
    foreground="#c77dff"  # morado neón claro
)
header.pack(pady=15)

# Línea brillante púrpura
linea = ttk.Frame(
    ventana,
    height=3,
    bootstyle="purple"
)
linea.pack(fill="x", padx=40, pady=(0,15))

# Botón de carga estilo neón
boton = ttk.Button(
    ventana,
    text="💾 CARGAR ARCHIVO",
    bootstyle="purple-outline",
    width=30,
    padding=10
)
boton.config(style="Neon.TButton")
boton.configure(command=cargar_archivo)
boton.pack(pady=15)

# PANEL (Card) estilo neon
card = ttk.Frame(
    ventana,
    padding=15,
    bootstyle="dark"
)
card.pack(fill="both", expand=True, padx=25, pady=10)

# Borde neón simulado
card.configure(borderwidth=3)
card.configure(relief="solid")
card.configure(style="NeonCard.TFrame")

titulo_card = ttk.Label(
    card,
    text="📄 Resultados del análisis",
    font=("Segoe UI", 16, "bold"),
    foreground="#e0aaff"  # morado pastel brillante
)
titulo_card.pack(anchor="w", pady=5)

# Caja de resultados estilo HACKER / TERMINAL
text_result = ttk.Text(
    card,
    height=12,
    font=("Consolas", 12),
    wrap="word",
    background="#121212",
    foreground="#d9b3ff",  # morado claro neón
    insertbackground="#c77dff"
)
text_result.pack(fill="both", expand=True)

text_result.config(state="disabled")

# ========== ESTILOS NEÓN PERSONALIZADOS ==========

style = ttk.Style()

# Botón morado neón
style.configure(
    "Neon.TButton",
    font=("Segoe UI", 12, "bold"),
    foreground="#e0aaff",
    padding=10,
    borderwidth=2,
    relief="flat"
)

# Al pasar el mouse → efecto glow
style.map(
    "Neon.TButton",
    foreground=[("active", "white")],
    background=[("active", "#9d4edd")],
    bordercolor=[("active", "#c77dff")]
)

# Card con borde neón
style.configure(
    "NeonCard.TFrame",
    background="#1a1a1d",
    bordercolor="#b517ff"
)

ventana.mainloop()
