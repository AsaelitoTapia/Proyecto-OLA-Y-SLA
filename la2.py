import os
import tkinter as tk
from tkinter import ttk, messagebox
from fpdf import FPDF
from datetime import datetime

# --- CLASE DEL PDF ---
class PDFDinamico(FPDF):
    def __init__(self, titulo_doc, proyecto):
        super().__init__()
        self.titulo_doc = titulo_doc.upper()
        self.proyecto = proyecto
        self.set_auto_page_break(auto=True, margin=20)
        
    def header(self):
        if self.page_no() > 1:
            self.set_font("Arial", "B", 8)
            self.set_text_color(100, 100, 100)
            self.cell(95, 5, self.proyecto[:40], 0, 0, "L")
            self.set_font("Arial", "", 7)
            self.cell(0, 5, f"Documento: {self.titulo_doc}", 0, 1, "R")
            self.line(10, 22, 200, 22)
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Página {self.page_no()}", 0, 0, "C")

    def agregar_titulo(self, num, titulo):
        self.ln(5)
        self.set_font("Arial", "B", 12)
        self.set_fill_color(230, 235, 245)
        self.set_text_color(0, 51, 102)
        self.cell(0, 12, f"{num}. {titulo.upper()}", ln=True, fill=True, border=1)
        self.ln(4)
        self.set_text_color(0)

    def agregar_parrafo(self, texto):
        self.set_font("Arial", "", 10)
        self.multi_cell(0, 6, texto)
        self.ln(4)


# --- LÓGICA DE GENERACIÓN ---
def generar_pdf_desde_cero(datos_portada, secciones):
    pdf = PDFDinamico(datos_portada["titulo_doc"], datos_portada["proyecto"])
    
    # --- P1: PORTADA ---
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Arial", "B", 24)
    pdf.multi_cell(0, 12, datos_portada["titulo_doc"], align="C")
    
    pdf.ln(15)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"PROYECTO: {datos_portada['proyecto']}", ln=True, align="C")
    
    pdf.ln(20)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 7, "AUTOR / RESPONSABLE:", ln=True, align="C")
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 6, datos_portada["autor"], ln=True, align="C")
    
    pdf.ln(30)
    pdf.set_font("Arial", "B", 10)
    pdf.cell(0, 10, f"FECHA DE EMISIÓN: {datetime.now().strftime('%d/%m/%Y')}", ln=True, align="C")

    # --- P2: CONTENIDO DINÁMICO ---
    pdf.add_page()
    for i, seccion in enumerate(secciones, start=1):
        pdf.agregar_titulo(i, seccion["titulo"])
        pdf.agregar_parrafo(seccion["contenido"])

    # Guardar archivo
    nombre_seguro = datos_portada['titulo_doc'].replace(" ", "_")
    nombre_archivo = f"{nombre_seguro}_Generado.pdf"
    pdf.output(nombre_archivo)
    return nombre_archivo


# --- INTERFAZ GRÁFICA ---
class AppConstructorPDF:
    def __init__(self, root):
        self.root = root
        self.root.title("Constructor Dinámico de PDF")
        self.root.geometry("600x700")
        self.root.config(padx=15, pady=15)
        
        self.secciones_agregadas = [] # Aquí guardaremos los textos del usuario

        # --- SECCIÓN: PORTADA ---
        frame_portada = ttk.LabelFrame(root, text="1. Datos de la Portada", padding=(10, 10))
        frame_portada.pack(fill="x", pady=(0, 10))

        ttk.Label(frame_portada, text="Título del Documento:").grid(row=0, column=0, sticky="w", pady=2)
        self.ent_titulo_doc = ttk.Entry(frame_portada, width=50)
        self.ent_titulo_doc.grid(row=0, column=1, pady=2, padx=5)

        ttk.Label(frame_portada, text="Nombre del Proyecto:").grid(row=1, column=0, sticky="w", pady=2)
        self.ent_proyecto = ttk.Entry(frame_portada, width=50)
        self.ent_proyecto.grid(row=1, column=1, pady=2, padx=5)

        ttk.Label(frame_portada, text="Autor / Equipo:").grid(row=2, column=0, sticky="w", pady=2)
        self.ent_autor = ttk.Entry(frame_portada, width=50)
        self.ent_autor.grid(row=2, column=1, pady=2, padx=5)

        # --- SECCIÓN: CONSTRUCTOR DE CONTENIDO ---
        frame_contenido = ttk.LabelFrame(root, text="2. Agregar Secciones al Documento", padding=(10, 10))
        frame_contenido.pack(fill="both", expand=True)

        ttk.Label(frame_contenido, text="Título de la Sección:").pack(anchor="w")
        self.ent_seccion_titulo = ttk.Entry(frame_contenido, width=70)
        self.ent_seccion_titulo.pack(pady=(0, 10), fill="x")

        ttk.Label(frame_contenido, text="Contenido (Párrafos):").pack(anchor="w")
        self.txt_seccion_contenido = tk.Text(frame_contenido, height=8, font=("Arial", 10))
        self.txt_seccion_contenido.pack(fill="x", pady=(0, 10))

        btn_agregar_seccion = ttk.Button(frame_contenido, text="➕ Agregar esta sección al PDF", command=self.agregar_seccion)
        btn_agregar_seccion.pack(pady=5)

        # Lista de secciones agregadas
        ttk.Label(frame_contenido, text="Secciones añadidas (orden de aparición):").pack(anchor="w", pady=(10,0))
        self.lista_secciones = tk.Listbox(frame_contenido, height=6)
        self.lista_secciones.pack(fill="x")

        btn_limpiar_lista = ttk.Button(frame_contenido, text="🗑️ Borrar todas las secciones", command=self.borrar_secciones)
        btn_limpiar_lista.pack(pady=5, anchor="e")

        # --- BOTÓN FINAL ---
        btn_generar = ttk.Button(root, text="📄 GENERAR PDF AHORA", command=self.procesar_pdf)
        btn_generar.pack(pady=15, ipadx=20, ipady=10)

    def agregar_seccion(self):
        titulo = self.ent_seccion_titulo.get().strip()
        contenido = self.txt_seccion_contenido.get("1.0", tk.END).strip()

        if not titulo or not contenido:
            messagebox.showwarning("Faltan datos", "Debes escribir un título y el contenido de la sección.")
            return

        # Guardar en memoria
        self.secciones_agregadas.append({
            "titulo": titulo,
            "contenido": contenido
        })

        # Mostrar en la lista visual
        self.lista_secciones.insert(tk.END, f"{len(self.secciones_agregadas)}. {titulo}")

        # Limpiar los campos para la siguiente sección
        self.ent_seccion_titulo.delete(0, tk.END)
        self.txt_seccion_contenido.delete("1.0", tk.END)
        messagebox.showinfo("Sección Agregada", "Sección añadida. Puedes escribir la siguiente.")

    def borrar_secciones(self):
        self.secciones_agregadas.clear()
        self.lista_secciones.delete(0, tk.END)

    def procesar_pdf(self):
        # Validar que haya al menos los datos de la portada
        datos_portada = {
            "titulo_doc": self.ent_titulo_doc.get().strip(),
            "proyecto": self.ent_proyecto.get().strip(),
            "autor": self.ent_autor.get().strip()
        }

        if not datos_portada["titulo_doc"] or not datos_portada["proyecto"]:
            messagebox.showwarning("Error", "Debes llenar el Título del Documento y el Proyecto en la Portada.")
            return

        if len(self.secciones_agregadas) == 0:
            respuesta = messagebox.askyesno("Sin contenido", "No has agregado ninguna sección. ¿Generar solo la portada?")
            if not respuesta:
                return

        try:
            nombre_archivo = generar_pdf_desde_cero(datos_portada, self.secciones_agregadas)
            messagebox.showinfo("Éxito", f"¡Documento creado desde cero!\n\nSe guardó como:\n{nombre_archivo}")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error al generar el PDF:\n{str(e)}")


if __name__ == "__main__":
    ventana = tk.Tk()
    app = AppConstructorPDF(ventana)
    ventana.mainloop()