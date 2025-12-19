import customtkinter as ctk
from tkinter import filedialog, messagebox
import fitz  # PyMuPDF
import os
import threading # Para que la app no se bloquee
import ctypes
import sys


try:
    myappid = 'mi.extractor.pdf.v1' 
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
except:
    pass

class ExtractorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Extractor de Imágenes PDF Pro")
        self.geometry("500x450")
        ctk.set_appearance_mode("dark")
        
        try:
            def resource_path(relative_path):
                try:
                    base_path = sys._MEIPASS
                except Exception:
                    base_path = os.path.abspath(".")
                return os.path.join(base_path, relative_path)

            self.iconbitmap(resource_path("logo.ico"))
        except Exception:
            pass  # Si no encuentra el icono, continúa sin él

        # Variables de control
        self.pdf_path = ""
        self.dest_folder = ""

        # --- UI Elements ---
        self.label = ctk.CTkLabel(self, text="Extractor de Imágenes PDF", font=("Arial", 22, "bold"))
        self.label.pack(pady=20)

        # 1. Selección PDF
        self.btn_select = ctk.CTkButton(self, text="Seleccionar PDF", command=self.seleccionar_archivo)
        self.btn_select.pack(pady=5)
        self.lbl_archivo = ctk.CTkLabel(self, text="Ningún archivo seleccionado", wraplength=400, text_color="gray")
        self.lbl_archivo.pack(pady=5)

        # 2. Selección Destino
        self.btn_dest = ctk.CTkButton(self, text="Carpeta de Destino", command=self.seleccionar_destino, fg_color="#555555")
        self.btn_dest.pack(pady=5)
        self.lbl_destino = ctk.CTkLabel(self, text="No se ha elegido destino", wraplength=400, text_color="gray")
        self.lbl_destino.pack(pady=5)

        # 3. Barra de Progreso (oculta al inicio)
        self.progress_bar = ctk.CTkProgressBar(self, width=350)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=20)
        
        self.lbl_status = ctk.CTkLabel(self, text="", font=("Arial", 12))
        self.lbl_status.pack()

        # 4. Botón Acción
        self.btn_extraer = ctk.CTkButton(self, text="Iniciar Extracción", command=self.iniciar_hilo_extraccion, 
                                        fg_color="green", hover_color="#054d05", state="disabled")
        self.btn_extraer.pack(pady=20)

    def seleccionar_archivo(self):
        file = filedialog.askopenfilename(filetypes=[("Archivos PDF", "*.pdf")])
        if file:
            self.pdf_path = file
            self.lbl_archivo.configure(text=f"Archivo: {os.path.basename(file)}", text_color="white")
            self.verificar_listo()

    def seleccionar_destino(self):
        folder = filedialog.askdirectory()
        if folder:
            self.dest_folder = folder
            self.lbl_destino.configure(text=f"Destino: {folder}", text_color="white")
            self.verificar_listo()

    def verificar_listo(self):
        if self.pdf_path and self.dest_folder:
            self.btn_extraer.configure(state="normal")

    def iniciar_hilo_extraccion(self):
        # Deshabilitar botones para evitar doble clic
        self.btn_extraer.configure(state="disabled")
        self.btn_select.configure(state="disabled")
        
        # Ejecuta la extracción en un hilo separado
        hilo = threading.Thread(target=self.extraer_logic)
        hilo.start()

    def extraer_logic(self):
        doc = None
        try:
            doc = fitz.open(self.pdf_path)
            total_paginas = len(doc)
            count = 0
            
            for i in range(total_paginas):
                # Actualiza barra de progreso (va de 0 a 1)
                progreso = (i + 1) / total_paginas
                # Usar after para actualizar la UI de forma segura desde el hilo principal
                self.after(0, lambda p=progreso, idx=i: self._actualizar_ui_progreso(p, idx, total_paginas))
                
                for img_index, img in enumerate(doc.get_page_images(i)):
                    xref = img[0]
                    base_image = doc.extract_image(xref)
                    image_bytes = base_image["image"]
                    ext = base_image["ext"]
                    
                    filename = f"img_p{i+1}_{img_index}.{ext}"
                    ruta_final = os.path.join(self.dest_folder, filename)
                    
                    with open(ruta_final, "wb") as f:
                        f.write(image_bytes)
                    count += 1

            self.after(0, lambda: self.lbl_status.configure(text="¡Completado!"))
            self.after(0, lambda: messagebox.showinfo("Éxito", f"Proceso finalizado.\nImágenes extraídas: {count}"))
            
        except Exception as e:
            self.after(0, lambda: messagebox.showerror("Error", f"Ocurrió un error: {e}"))
        finally:
            if doc:
                doc.close()
            # Reestablecer interfaz
            self.after(0, self._restaurar_botones)

    def _actualizar_ui_progreso(self, progreso, i, total):
        self.progress_bar.set(progreso)
        self.lbl_status.configure(text=f"Procesando página {i+1} de {total}...")

    def _restaurar_botones(self):
        self.btn_extraer.configure(state="normal")
        self.btn_select.configure(state="normal")
        self.progress_bar.set(0)

if __name__ == "__main__":
    app = ExtractorApp()
    app.mainloop()