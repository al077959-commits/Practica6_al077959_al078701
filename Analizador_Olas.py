import subprocess
import sys
import numpy as np
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox
import os

# ------------------ Verificar e instalar fpdf ------------------
try:
    from fpdf import FPDF
except ImportError:
    print("La librería fpdf no está instalada. Instalando ahora...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fpdf"])
    from fpdf import FPDF

# Variables globales para guardar los datos
alturas_global = None
periodos_global = None

# ================= FUNCIONES =================

def cargar_archivo():
    global alturas_global, periodos_global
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
        alturas_global = datos[:, 0]
        periodos_global = datos[:, 1]

        # --- CALCULO DE ALTURAS ---
        Hmax = np.max(alturas_global)
        Hprom = np.mean(alturas_global)
        HRMS = np.sqrt(np.mean(alturas_global**2))
        Hmed = np.median(alturas_global)
        Hsig = np.percentile(alturas_global, 33)
        H10 = np.percentile(alturas_global, 90)
        H100 = np.percentile(alturas_global, 100)

        # --- CALCULO DE PERIODOS ---
        Tmax = np.max(periodos_global)
        Tprom = np.mean(periodos_global)
        Tmed = np.median(periodos_global)
        Tsig = np.percentile(periodos_global, 33)
        T10 = np.percentile(periodos_global, 90)
        T100 = np.percentile(periodos_global, 100)

        # --- MOSTRAR RESULTADOS EN LA INTERFAZ (ESPAÑOL) ---
        resultado = (
            f"\n✨ RESULTADOS DEL ANÁLISIS ✨\n\n"
            f"--- ALTURAS ---\n"
            f"Altura máxima: {Hmax:.2f} m\n"
            f"Altura promedio: {Hprom:.2f} m\n"
            f"Altura RMS: {HRMS:.2f} m\n"
            f"Altura mediana: {Hmed:.2f} m\n"
            f"Altura significativa: {Hsig:.2f} m\n"
            f"Altura 10%: {H10:.2f} m\n"
            f"Altura 100%: {H100:.2f} m\n\n"
            f"--- PERIODOS ---\n"
            f"Periodo máximo: {Tmax:.2f} s\n"
            f"Periodo promedio: {Tprom:.2f} s\n"
            f"Periodo mediano: {Tmed:.2f} s\n"
            f"Periodo significativo: {Tsig:.2f} s\n"
            f"Periodo 10%: {T10:.2f} s\n"
            f"Periodo 100%: {T100:.2f} s\n"
        )

        text_result.config(state="normal")
        text_result.delete("1.0", "end")
        text_result.insert("end", resultado)
        text_result.config(state="disabled")

    except:
        messagebox.showerror("Error", "Los datos no tienen el formato esperado (2 columnas).")

def generar_pdf():
    global alturas_global, periodos_global

    if alturas_global is None or periodos_global is None:
        messagebox.showwarning("Aviso", "Primero debes cargar un archivo de datos.")
        return

    carpeta = filedialog.askdirectory(title="Selecciona la carpeta para guardar los PDFs")
    if not carpeta:
        return

    # ================= PDF de Alturas =================
    Hmax = np.max(alturas_global)
    Hprom = np.mean(alturas_global)
    HRMS = np.sqrt(np.mean(alturas_global**2))
    Hmed = np.median(alturas_global)
    Hsig = np.percentile(alturas_global, 33)
    H10 = np.percentile(alturas_global, 90)
    H100 = np.percentile(alturas_global, 100)

    pdf_h = FPDF()
    pdf_h.add_page()
    pdf_h.set_font("Arial", "B", 16)
    pdf_h.cell(0, 10, "Resultados de Alturas de Olas", ln=True, align="C")
    pdf_h.set_font("Arial", "", 12)
    pdf_h.ln(10)
    pdf_h.multi_cell(0, 8, f"""
Altura máxima: {Hmax:.2f} m
Altura promedio: {Hprom:.2f} m
Altura RMS: {HRMS:.2f} m
Altura mediana: {Hmed:.2f} m
Altura significativa: {Hsig:.2f} m
Altura 10%: {H10:.2f} m
Altura 100%: {H100:.2f} m
""")
    ruta_hw = os.path.join(carpeta, "Hw.pdf")
    pdf_h.output(ruta_hw)

    # ================= PDF de Periodos =================
    Tmax = np.max(periodos_global)
    Tprom = np.mean(periodos_global)
    Tmed = np.median(periodos_global)
    Tsig = np.percentile(periodos_global, 33)
    T10 = np.percentile(periodos_global, 90)
    T100 = np.percentile(periodos_global, 100)

    pdf_p = FPDF()
    pdf_p.add_page()
    pdf_p.set_font("Arial", "B", 16)
    pdf_p.cell(0, 10, "Resultados de Periodos de Olas", ln=True, align="C")
    pdf_p.set_font("Arial", "", 12)
    pdf_p.ln(10)
    pdf_p.multi_cell(0, 8, f"""
Periodo máximo: {Tmax:.2f} s
Periodo promedio: {Tprom:.2f} s
Periodo mediano: {Tmed:.2f} s
Periodo significativo: {Tsig:.2f} s
Periodo 10%: {T10:.2f} s
Periodo 100%: {T100:.2f} s
""")
    ruta_pw = os.path.join(carpeta, "Pw.pdf")
    pdf_p.output(ruta_pw)

    messagebox.showinfo("Éxito", f"PDFs guardados en:\n{carpeta}")

# ================= INTERFAZ =================
ventana = ttk.Window(title="💜🌙 Analizador de Olas", themename="darkly")
ventana.geometry("650x580")
ventana.configure(bg="#0b0b0d")

header = ttk.Label(
    ventana,
    text="🌊 ANALIZADOR DE OLAS",
    font=("Segoe UI", 24, "bold"),
    foreground="#c77dff"
)
header.pack(pady=15)

linea = ttk.Frame(ventana, height=3, bootstyle="purple")
linea.pack(fill="x", padx=40, pady=(0,15))

boton_cargar = ttk.Button(
    ventana,
    text="💾 CARGAR ARCHIVO",
    bootstyle="purple-outline",
    width=30,
    padding=10,
    command=cargar_archivo
)
boton_cargar.config(style="Neon.TButton")
boton_cargar.pack(pady=10)

boton_pdf = ttk.Button(
    ventana,
    text="📄 DESCARGAR PDFs",
    bootstyle="purple-outline",
    width=30,
    padding=10,
    command=generar_pdf
)
boton_pdf.config(style="Neon.TButton")
boton_pdf.pack(pady=10)

card = ttk.Frame(ventana, padding=15, bootstyle="dark")
card.pack(fill="both", expand=True, padx=25, pady=10)
card.configure(borderwidth=3, relief="solid", style="NeonCard.TFrame")

titulo_card = ttk.Label(
    card,
    text="📄 Resultados del análisis",
    font=("Segoe UI", 16, "bold"),
    foreground="#e0aaff"
)
titulo_card.pack(anchor="w", pady=5)

text_result = ttk.Text(
    card,
    height=16,
    font=("Consolas", 12),
    wrap="word",
    background="#121212",
    foreground="#d9b3ff",
    insertbackground="#c77dff"
)
text_result.pack(fill="both", expand=True)
text_result.config(state="disabled")

# ========== ESTILOS NEÓN PERSONALIZADOS ==========
style = ttk.Style()
style.configure(
    "Neon.TButton",
    font=("Segoe UI", 12, "bold"),
    foreground="#e0aaff",
    padding=10,
    borderwidth=2,
    relief="flat"
)
style.map(
    "Neon.TButton",
    foreground=[("active", "white")],
    background=[("active", "#9d4edd")],
    bordercolor=[("active", "#c77dff")]
)
style.configure(
    "NeonCard.TFrame",
    background="#1a1a1d",
    bordercolor="#b517ff"
)

ventana.mainloop()
