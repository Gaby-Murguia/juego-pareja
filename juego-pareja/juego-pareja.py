import os
import random
import tkinter as tk
from tkinter import messagebox

from PIL import Image, ImageTk
from tkvideo import tkvideo


class PropuestaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Una sorpresa para el amor de mi vida 💖")
        self.root.geometry("600x550")
        self.root.resizable(False, False)

        # Contador secreto de clics para el botón real
        self.clics_boton_real = 0

        self.bg_color_respaldo = "#ffe4e1"
        self.root.configure(bg=self.bg_color_respaldo)

        # Detectar la ruta exacta de la subcarpeta 'resources'
        carpeta_script = os.path.dirname(os.path.abspath(__file__))
        self.directorio_actual = os.path.join(carpeta_script, "resources")

        # Historial de texto para la aventura gráfica (Pantalla 1)
        self.historia_textos = [
            "Hola mi amor... 🥰",
            "He estado pensando mucho en todo el tiempo que llevamos juntas...",
        ]
        self.index_historia = 0

        # 🎨 CUESTIONARIO CON FONDOS DINÁMICOS INDIVIDUALES
        # Formato: ("Pregunta", "Respuesta Correcta", "nombre_del_fondo_en_resources.png/.jpg")
        # NOTA: Cambia los nombres por tus archivos reales y añade más si deseas (hasta 5)
        self.preguntas = [
            (
                "¿En qué mes nos hicimos novias/comenzamos a salir? (ej: enero)",
                "1",
                "fondo_pregunta1.png",
            ),
            ("¿Cuál fue el lugar de nuestra primera cita?", "2", "fondo_pregunta2.png"),
            (
                "¿Qué comida pedimos en nuestra primera salida juntas?",
                "3",
                "fondo_pregunta3.png",
            ),
            ("¿Cuál es mi mayor manía o costumbre?", "4", "fondo_pregunta4.png"),
            (
                "¿De qué color te gustaría que fuera el sillón de nuestra sala?",
                "5",
                "fondo_pregunta5.png",
            ),
        ]
        self.index_pregunta = 0

        # Iniciar el programa mostrando la primera pantalla
        self.pantalla_historia()

    def cargar_imagen_fondo(self, nombre_archivo):
        ruta_fondo = os.path.join(self.directorio_actual, nombre_archivo)
        if os.path.exists(ruta_fondo):
            imagen_original = Image.open(ruta_fondo)
            imagen_redimensionada = imagen_original.resize(
                (600, 550), Image.Resampling.LANCZOS
            )
            self.foto_fondo = ImageTk.PhotoImage(imagen_redimensionada)
        else:
            self.foto_fondo = None

    def limpiar_pantalla(self, nombre_fondo_siguiente):
        # Borra limpiamente todo lo anterior antes de pintar lo nuevo
        for widget in self.root.winfo_children():
            widget.destroy()

        # Pinta la nueva imagen de fondo en la capa inicial trasera
        self.cargar_imagen_fondo(nombre_fondo_siguiente)
        if self.foto_fondo:
            lbl_bg = tk.Label(self.root, image=self.foto_fondo)
            lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
            lbl_bg.image = self.foto_fondo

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

        pregunta = tk.Label(
            self.root,
            text="¿Aceptas un reto de preguntas para obtener un premio final? 🎁",
            font=("Comic Sans MS", 15, "bold"),
            bg="#f3bdf1",
            fg="#c50dee",
            wraplength=500,
        )
        pregunta.place(relx=0.5, rely=0.3, anchor="center")

        # Botónes Broma que huyen 1
        self.btn_sorpresa1 = tk.Button(
            self.root,
            text="SI 🎁",
            font=("Comic Sans MS", 12),
            bg="#36f4b5",
            fg="white",
        )
        self.btn_sorpresa1.place(
            relx=0.5, rely=0.5, anchor="center", width=140, height=45
        )
        self.btn_sorpresa1.bind(
            "<Enter>", lambda event: self.mover_boton_broma(event, self.btn_sorpresa1)
        )

        # Botónes Broma que huyen 2
        self.btn_sorpresa2 = tk.Button(
            self.root,
            text="SI 🏡",
            font=("Comic Sans MS", 12),
            bg="#a836f4",
            fg="white",
        )
        self.btn_sorpresa2.place(
            relx=0.5, rely=0.6, anchor="center", width=140, height=45
        )
        self.btn_sorpresa2.bind(
            "<Enter>", lambda event: self.mover_boton_broma(event, self.btn_sorpresa2)
        )

        # Botón Real para avanzar (¡Sin el comando directo para que funcione tu contador!)
        self.btn_iniciar = tk.Button(
            self.root,
            text="SI ❤️",
            font=("Comic Sans MS", 12, "bold"),
            bg="#4c66af",
            fg="white",
        )
        self.btn_iniciar.place(
            relx=0.5, rely=0.7, anchor="center", width=140, height=45
        )
        self.btn_iniciar.bind(
            "<ButtonRelease-1>",
            lambda event: self.mover_boton_real(event, self.btn_iniciar),
        )

        # Botónes Broma que huyen 3
        self.btn_sorpresa3 = tk.Button(
            self.root,
            text="SI 🔑",
            font=("Comic Sans MS", 12),
            bg="#36f4b5",
            fg="white",
        )
        self.btn_sorpresa3.place(
            relx=0.5, rely=0.8, anchor="center", width=140, height=45
        )
        self.btn_sorpresa3.bind(
            "<Enter>", lambda event: self.mover_boton_broma(event, self.btn_sorpresa3)
        )

    # MOVER EL BOTÓN DE BROMA (CON TU RANGO DE TEXTO Y COLORES RGB INFINITOS)
    def mover_boton_broma(self, event, boton_a_mover):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        color_rgb_aleatorio = f"#{r:02x}{g:02x}{b:02x}"

        # Tu rango preferido aprobado que no desborda tu pantalla
        nuevo_x = random.randint(-300, 250)
        nuevo_y = random.randint(15, 50)

        boton_a_mover.place(x=nuevo_x, y=nuevo_y, anchor="nw")
        boton_a_mover.config(bg=color_rgb_aleatorio)

    # MOVER EL BOTÓN REAL Y CONTAR HASTA 3 CLICS ANTES DE AVANZAR
    def mover_boton_real(self, event, boton_a_mover):
        self.clics_boton_real += 1

        # Si aún no completa los 3 clics, el botón real cambia de color, salta y congela la pantalla
        if self.clics_boton_real < 3:
            r = random.randint(100, 255)
            g = random.randint(100, 255)
            b = random.randint(100, 255)
            color_rgb = f"#{r:02x}{g:02x}{b:02x}"

            nuevo_x = random.randint(-300, 250)
            nuevo_y = random.randint(15, 50)

            boton_a_mover.place(x=nuevo_x, y=nuevo_y, anchor="nw")
            boton_a_mover.config(bg=color_rgb)
            return  # Detiene la función de golpe para que NO salte al cuestionario todavía

        # Al tercer clic completado con éxito, avanza
        self.pantalla_cuestionario()

    # --- PANTALLA 3: EL CUESTIONARIO (CON CAPAS DE ORDEN EN TUS FOTOS) ---
    def pantalla_cuestionario(self):
        # 1. Obtenemos el nombre de la imagen de fondo asignada a esta pregunta específica
        fondo_pregunta_actual = self.preguntas[self.index_pregunta][2]

        # 2. Limpiamos y forzamos el dibujado de la foto abajo del todo
        self.limpiar_pantalla(fondo_pregunta_actual)

        total_preguntas = len(self.preguntas)

        # Contador de progreso (Usamos .place para que flote impecable arriba de tu foto)
        self.lbl_progreso = tk.Label(
            self.root,
            text=f"Pregunta {self.index_pregunta + 1} de {total_preguntas}",
            font=("Comic Sans MS", 12, "bold"),
            bg="#f3bdf1",
            fg="#c50dee",
            bd=1,
            relief="solid",
            padx=5,
        )
        self.lbl_progreso.place(relx=0.5, rely=0.15, anchor="center")

        # Texto de la pregunta (Flotando arriba de la foto)
        texto_pregunta = self.preguntas[self.index_pregunta][0]
        self.lbl_pregunta = tk.Label(
            self.root,
            text=texto_pregunta,
            font=("Comic Sans MS", 14, "bold"),
            bg="#f3bdf1",
            fg="#212529",
            wraplength=500,
            bd=1,
            relief="solid",
            padx=10,
            pady=10,
        )
        self.lbl_pregunta.place(relx=0.5, rely=0.35, anchor="center")

        # Campo de entrada blanco para escribir la respuesta (Flotando arriba de la foto)
        self.entrada_respuesta = tk.Entry(
            self.root,
            font=(
                "Comic Sans MS",
                13,
            ),
            justify="center",
            width=30,
            bg="#f3bdf1",
        )
        self.entrada_respuesta.place(relx=0.5, rely=0.60, anchor="center")
        self.entrada_respuesta.focus()

        # Botón para verificar la respuesta (Flotando arriba de la foto)
        btn_verificar = tk.Button(
            self.root,
            text="Responder 🎯",
            font=("Comic Sans MS", 12, "bold"),
            bg="#d63384",
            fg="white",
            command=self.verificar_respuesta,
        )
        btn_verificar.place(relx=0.5, rely=0.80, anchor="center", width=160, height=40)

    def verificar_respuesta(self):
        respuesta_usuario = self.entrada_respuesta.get().strip().lower()
        respuesta_correcta = self.preguntas[self.index_pregunta][1].lower()

        if respuesta_usuario == respuesta_correcta:
            self.index_pregunta += 1
            if self.index_pregunta < len(self.preguntas):
                # Recarga la pantalla con el nuevo fondo dinámico de la siguiente pregunta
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
        # Puedes poner una última foto de fondo para el momento del video
        self.limpiar_pantalla("fondo_pantalla_4.png")

        # Contenedor negro para el reproductor de video MP4
        lbl_video = tk.Label(self.root, bg="black", width=400, height=250)
        lbl_video.place(relx=0.5, rely=0.32, anchor="center", width=400, height=250)

        # Buscar el archivo de video en tu carpeta resources
        nombre_video = os.path.join(self.directorio_actual, "propuesta.MP4")

        if os.path.exists(nombre_video):
            player = tkvideo(nombre_video, lbl_video, loop=1, size=(400, 250))
            player.play()
        else:
            lbl_video.config(
                text=f"✨ [Video de la propuesta] ✨\nNo se encontró en:\n{nombre_video}",
                fg="white",
                bg="black",
                font=("Comic Sans MS", 10, "italic"),
                wraplength=380,
            )

        # Mensaje de propuesta flotando debajo del reproductor
        lbl_propuesta = tk.Label(
            self.root,
            text="¿Te mudarías conmigo a nuestra propia casa? 🏡🔑",
            font=("Comic Sans MS", 15, "bold"),
            bg="#f3bdf1",
            fg="#c50dee",
            bd=1,
            relief="solid",
            padx=5,
            pady=5,
        )
        lbl_propuesta.place(relx=0.5, rely=0.68, anchor="center")

        # Panel de botones de decisión final
        frame_botones = tk.Frame(self.root)
        frame_botones.place(relx=0.5, rely=0.82, anchor="center")

        # --- BOTÓN SÍ (SIN BORDES NI BLOQUES BLANCOS) ---
        btn_si = tk.Button(
            self.root,
            text="¡SÍ, ACEPTO! 🍾",
            font=("Comic Sans MS", 12, "bold"),
            bg="#4caf50",
            fg="white",
            command=self.celebracion_final,
            # 📌 EL TRUCO: Eliminamos todos los bordes, relieves y marcos del sistema
            relief="flat",  # Hace que el botón sea completamente plano
            bd=0,  # Quita el borde exterior del botón
            highlightthickness=0,  # Elimina el recuadro blanco de enfoque
            activebackground="#45a049",  # Color cuando se hace clic (un verde un poco más oscuro)
            activeforeground="white",
        )
        btn_si.place(relx=0.35, rely=0.82, anchor="center", width=140, height=45)

        # --- BOTÓN NO (SIN BORDES NI BLOQUES BLANCOS) ---
        btn_no = tk.Button(
            self.root,
            text="No 😢",
            font=("Comic Sans MS", 12, "bold"),
            bg="#f44336",
            fg="white",
            command=self.respuesta_invalida,
            # 📌 EL TRUCO: Mismos parámetros para limpiar por completo el botón rojo
            relief="flat",
            bd=0,
            highlightthickness=0,
            activebackground="#da190b",  # Color cuando se hace clic (un rojo un poco más oscuro)
            activeforeground="white",
        )
        btn_no.place(relx=0.65, rely=0.82, anchor="center", width=140, height=45)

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


# Ejecución de la aplicación de Tkinter
if __name__ == "__main__":
    root = tk.Tk()
    app = PropuestaApp(root)
    root.mainloop()
