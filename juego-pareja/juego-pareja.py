import tkinter as tk
from tkinter import messagebox
import random
import os
from PIL import Image, ImageTk
from tkvideo import tkvideo


class PropuestaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Una sorpresa para el amor de mi vida 💖")
        self.root.geometry("600x550")  # Aumentamos un poco el tamaño para el video
        #self.root.resizable(False, False)

        self.bg_color_respaldo = "#ffe4e1"
        self.root.configure(bg=self.bg_color_respaldo)

        carpeta_script = os.path.dirname(os.path.abspath(__file__))

        # 2. Apunta directamente a la subcarpeta 'resources'
        self.directorio_actual = os.path.join(carpeta_script, "resources")

        # Historial de texto para la aventura gráfica
        self.historia_textos = [
            "Hola mi amor... 🥰",
            "He estado pensando mucho en todo el tiempo que llevamos juntas...",
        ]
        self.index_historia = 0

        # Preguntas del cuestionario
        # IMPORTANTE: Escribe las respuestas en minúsculas y sin acentos
        self.preguntas = [
            ("¿En qué mes nos hicimos novias/comenzamos a salir? (ej: enero)", "1")
        ]
        self.index_pregunta = 0

        # Iniciar la primera pantalla
        self.pantalla_historia()

    def cargar_imagen_fondo(self, nombre_archivo):
        # Busca dinámicamente el archivo que le indiques dentro de resources
        ruta_fondo = os.path.join(self.directorio_actual, nombre_archivo)
        if os.path.exists(ruta_fondo):
            imagen_original = Image.open(ruta_fondo)
            imagen_redimensionada = imagen_original.resize(
                (600, 550), Image.Resampling.LANCZOS
            )
            self.foto_fondo = ImageTk.PhotoImage(imagen_redimensionada)
        else:
            self.foto_fondo = None

    def aplicar_fondo(self):
        if self.foto_fondo:
            lbl_bg = tk.Label(self.root, image=self.foto_fondo)
            lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
            lbl_bg.image = self.foto_fondo

    def limpiar_pantalla(self, nombre_fondo_siguiente):
        for widget in self.root.winfo_children():
            widget.destroy()
        # Primero carga la nueva imagen y luego la estampa en el fondo
        self.cargar_imagen_fondo(nombre_fondo_siguiente)
        self.aplicar_fondo()

    # --- PANTALLA 1: AVENTURA GRÁFICA DE TEXTO ---
    def pantalla_historia(self):

        self.limpiar_pantalla("fondo_historia.png")

        self.label_historia = tk.Label(
            self.root,
            text="",
            font=("Comic Sans MS", 15, "italic"),
            bg="#f3bdf1",
            fg="#c50dee",
            wraplength=500,
            justify="center",
        )
        self.label_historia.place(relx=0.5, rely=0.4, anchor="center")

        self.btn_siguiente = tk.Button(
            self.root,
            text="Saber...➕",
            font=("Comic Sans MS", 12, "bold"),
            bg="#7c33d6",
            fg="white",
            command=self.mostrar_siguiente_texto,
        )
        self.btn_siguiente.pack(side="bottom", pady=60)
        self.mostrar_siguiente_texto()

    def mostrar_siguiente_texto(self):
        if self.index_historia < len(self.historia_textos):
            texto_actual = self.historia_textos[self.index_historia]
            self.animar_texto(texto_actual, 0)
            self.index_historia += 1
        else:
            self.pantalla_boton_broma()

    def animar_texto(self, texto, caracter_index):
        if caracter_index <= len(texto):
            self.label_historia.config(text=texto[:caracter_index])
            self.root.after(40, self.animar_texto, texto, caracter_index + 1)

    # --- PANTALLA 2: EL BOTÓN QUE HUYE ---
    def pantalla_boton_broma(self):
        self.limpiar_pantalla("fondo_broma.jpg")
        self.aplicar_fondo()

        pregunta = tk.Label(
            self.root,
            text="¿Aceptas un reto de preguntas para obtener un premio final? 🎁",
            font=("Comic Sans MS", 15, "bold"),
            bg="#f3bdf1",
            fg="#c50dee",
            wraplength=500,
        )
        pregunta.place(relx=0.5, rely=0.3, anchor="center")

        # ---BOTONES REAL Y FAKE PARA QUE ADIVIDE CUAL ES EL CORRECTO Y CONTINUAR
        # Botón Real para avanzar
        self.btn_iniciar = tk.Button(
            self.root,
            text="SI ❤️",
            font=("Comic Sans MS", 12, "bold"),
            bg="#4c66af",
            fg="white",
            command=self.pantalla_cuestionario,
        )
        self.btn_iniciar.place(relx=0.5, rely=0.5, anchor="center", width=140, height=45)

        # Botónes Broma que huyen 1
        self.btn_sorpresa1 = tk.Button(
            self.root, text="SI 🎁", font=("Comic Sans MS", 12), bg="#36f4b5", fg="white"
        )
        self.btn_sorpresa1.place(relx=0.5, rely=0.6, anchor="center", width=140, height=45)
        self.btn_sorpresa1.bind("<Enter>", lambda event: self.mover_boton_broma(event, self.btn_sorpresa1))

        # Botónes Broma que huyen 2
        self.btn_sorpresa2 = tk.Button(
            self.root, text="SI 😲", font=("Comic Sans MS", 12), bg="#a836f4", fg="white"
        )
        self.btn_sorpresa2.place(relx=0.5, rely=0.7, anchor="center", width=140, height=45)
        self.btn_sorpresa2.bind("<Enter>", lambda event: self.mover_boton_broma(event, self.btn_sorpresa2))

        # Botónes Broma que huyen 3
        self.btn_sorpresa3 = tk.Button(
            self.root,
            text="SI 🫣",
            font=("Comic Sans MS", 12),
            bg="#36f4b5",
            fg="white",
        )
        self.btn_sorpresa3.place(relx=0.5, rely=0.8, anchor="center", width=140, height=45)
        self.btn_sorpresa3.bind("<Enter>", lambda event: self.mover_boton_broma(event, self.btn_sorpresa3))

        
    # MOVER EL BOTÓN DE BROMA BASADO EN EL TAMAÑO DE LA IMAGEN DE FONDO
    def mover_boton_broma(self, event, boton_a_mover):
        # 1. Verificar si existe la imagen de fondo, si no, usar el tamaño por defecto (600x550)
        if self.foto_fondo:
            ancho_fondo = self.foto_fondo.width()
            alto_fondo = self.foto_fondo.height()
        else:
            ancho_fondo = 600
            alto_fondo = 550

        # 2. Medidas fijas de tus botones (140x45) dividido entre 2 para su centro
        radio_x = 140 / 2  # 70 píxeles
        radio_y = 45 / 2   # 22.5 píxeles

        # 3. Calcular el rango permitido para el CENTRO del botón dentro de la IMAGEN
        # Agregamos 25 píxeles de margen extra para que no toquen las orillas del PNG
        limite_min_x = int(radio_x + 25)
        limite_max_x = int(ancho_fondo - radio_x - 25)

        # Dejamos libre la parte superior (donde está la pregunta) iniciando en el píxel 180
        limite_min_y = 180
        limite_max_y = int(alto_fondo - radio_y - 25)

        # 4. Generar la coordenada aleatoria dentro de la imagen
        nuevo_x = random.randint(limite_min_x, limite_max_x)
        nuevo_y = random.randint(limite_min_y, limite_max_y)

        # 5. Mover el botón con anclaje al centro
        boton_a_mover.place(x=nuevo_x, y=nuevo_y, anchor="center")




    # --- PANTALLA 3: EL CUESTIONARIO (5 PREGUNTAS) ---
    def pantalla_cuestionario(self):
        self.limpiar_pantalla()

        self.lbl_progreso = tk.Label(
            self.root,
            text=f"Pregunta {self.index_pregunta + 1} de 5",
            font=("Comic Sans MS", 12, "bold"),
            bg="#ffe4e1",
            fg="#6c757d",
        )
        self.lbl_progreso.pack(pady=25)

        self.lbl_pregunta = tk.Label(
            self.root,
            text=self.preguntas[self.index_pregunta][0],
            font=("Comic Sans MS", 14, "bold"),
            bg="#ffe4e1",
            fg="#212529",
            wraplength=500,
        )
        self.lbl_pregunta.pack(pady=40)

        self.entrada_respuesta = tk.Entry(
            self.root, font=("Comic Sans MS", 13), justify="center", width=30
        )
        self.entrada_respuesta.pack(pady=10)
        self.entrada_respuesta.focus()

        btn_verificar = tk.Button(
            self.root,
            text="Responder 🎯",
            font=("Comic Sans MS", 12, "bold"),
            bg="#d63384",
            fg="white",
            command=self.verificar_respuesta,
        )
        btn_verificar.pack(pady=40)

    def verificar_respuesta(self):
        respuesta_usuario = self.entrada_respuesta.get().strip().lower()
        respuesta_correcta = self.preguntas[self.index_pregunta][1].lower()

        if respuesta_usuario == respuesta_correcta:
            self.index_pregunta += 1
            if self.index_pregunta < 5:
                self.pantalla_cuestionario()
            else:
                self.pantalla_gran_propuesta()
        else:
            messagebox.showerror(
                "¡Ups! 🤭",
                "Esa no es la respuesta correcta, mi amor. ¡Haz memoria e inténtalo otra vez!",
            )

    # --- PANTALLA 4: LA GRAN PROPUESTA FINAL (CON VIDEO MP4) ---
    def pantalla_gran_propuesta(self):
        self.limpiar_pantalla()

        # Contenedor para el video MP4 (Configuramos el tamaño directamente en el Label)
        lbl_video = tk.Label(self.root, bg="black", width=400, height=250)
        lbl_video.pack(pady=20)

        # --- NOTA SOBRE TU ARCHIVO VIDEO ---
        # Esto busca la carpeta exacta donde está guardado este archivo .py
        directorio_actual = os.path.dirname(os.path.abspath(__file__))
        nombre_video = os.path.join(directorio_actual, "propuesta.MP4")

        if os.path.exists(nombre_video):
            # Inicializamos el reproductor de video en bucle (loop=1)
            player = tkvideo(nombre_video, lbl_video, loop=1, size=(400, 250))
            player.play()
        else:
            lbl_video.config(
                text="✨ [Video de la propuesta reproduciéndose] ✨\n(Asegúrate de colocar tu archivo MP4 en la carpeta)",
                fg="white",
                font=("Comic Sans MS", 12, "italic"),
            )

        # Mensaje debajo del video
        lbl_propuesta = tk.Label(
            self.root,
            text="¿Te mudarías conmigo a nuestra propia casa? 🏡🔑",
            font=("Comic Sans MS", 15, "bold"),
            bg="#ffe4e1",
            fg="#d63384",
        )
        lbl_propuesta.pack(pady=15)

        # Botones de decisión final
        frame_botones = tk.Frame(self.root, bg="#ffe4e1")
        frame_botones.pack(pady=10)

        btn_si = tk.Button(
            frame_botones,
            text="¡SÍ, ACEPTO! 🍾",
            font=("Comic Sans MS", 12, "bold"),
            bg="#4caf50",
            fg="white",
            command=self.celebracion_final,
            width=12,
        )
        btn_si.pack(side="left", padx=25)

        btn_no = tk.Button(
            frame_botones,
            text="No 😢",
            font=("Comic Sans MS", 12, "bold"),
            bg="#f44336",
            fg="white",
            command=self.respuesta_invalida,
            width=12,
        )
        btn_no.pack(side="right", padx=25)

    def celebracion_final(self):
        messagebox.showinfo(
            "¡OFICIALMENTE NOS MUDAMOS! 🎉🏡",
            "¡SABÍA QUE DIRÍAS QUE SÍ!\n\nNo puedo esperar para empezar esta nueva aventura juntas, decorar nuestro hogar y despertar a tu lado todos los días.\n\n¡TE AMO CON TODO MI CORAZÓN! ❤️",
        )
        self.root.destroy()

    def respuesta_invalida(self):
        messagebox.showwarning(
            "Error 404: Respuesta no válida ❌",
            "Tu corazón y el sistema saben perfectamente que quieres decir que SÍ. 😉\n\nInténtalo de nuevo, mi amor.",
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = PropuestaApp(root)
    root.mainloop()
