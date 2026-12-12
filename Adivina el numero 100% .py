# Importa Tkinter, la biblioteca para crear ventanas y botones.
import tkinter as tk
from tkinter import messagebox

# Define los colores del fondo, el panel y los textos de la interfaz.
BG = '#07aed8'
PANEL = '#262d37'
TEXT = '#f8fafc'
MUTED = '#ffffff'
YELLOW = '#ffff2c'

# Agrupa la interfaz gráfica y la lógica del juego.
class AdivinaApp:
    # Prepara la interfaz y los datos iniciales al crear la aplicación.
    def __init__(self, root):
        # Configura el título, el tamaño y el color de fondo de la ventana principal.
        self.root = root
        root.title('Adivina el número — Juego en Python')
        root.geometry('580x590')
        root.minsize(520, 560)
        root.configure(bg=BG)
        # Inicializa el rango de búsqueda, el contador de intentos y la propuesta.
        self.low, self.high, self.tries, self.guess = 1, 100, 0, None
        # Crea y coloca el encabezado del juego en la ventana principal.
        self.heading = tk.Label(root, text='🎮 ADIVINA EL NÚMERO', bg=BG, fg=YELLOW,
                                font=('Arial', 23, 'bold'))
        self.heading.pack(pady=(30, 12))
        # Muestra las instrucciones iniciales del juego.
        tk.Label(root, text='Piensa en secreto un número entero del 1 al 100.', bg=BG,
                 fg=MUTED, font=('Arial', 12)).pack()
        tk.Label(root, text='Yo intentaré adivinarlo con tus respuestas.', bg=BG,
                 fg=MUTED, font=('Arial', 12)).pack(pady=(4, 16))
        # Crea y coloca el panel donde se muestra la propuesta del programa.
        panel = tk.Frame(root, bg=PANEL, padx=18, pady=18)
        panel.pack(fill='x', padx=32)
        # Coloca en el panel la pregunta, la propuesta y el mensaje de estado.
        self.prompt = tk.Label(panel, text='¿Tu número es...?', bg=PANEL, fg=MUTED,
                               font=('Arial', 14))
        self.prompt.pack()
        self.number = tk.Label(panel, text='', bg=PANEL, fg=YELLOW,
                               font=('Arial', 78, 'bold'))
        self.number.pack(pady=(0, 3))
        self.status = tk.Label(panel, text='', bg=PANEL, fg=TEXT,
                               font=('Arial', 15, 'bold'), justify='center')
        self.status.pack(pady=(0, 6))
        # Crea el contenedor de los botones de respuesta.
        buttons = tk.Frame(root, bg=BG)
        buttons.pack(pady=22)
        # Crea el botón Mayor y lo conecta con el método que ajusta el límite inferior.
        self.btn_higher = tk.Button(buttons, text='⬆ MAYOR', command=self.higher,
                                    bg='#2563eb', fg='white', activebackground='#1d4ed8',
                                    font=('Arial', 12, 'bold'), width=12, height=2,
                                    relief='flat', cursor='hand2')
        self.btn_higher.grid(row=0, column=0, padx=5)
        # Crea el botón Menor y lo conecta con el método que ajusta el límite superior.
        self.btn_lower = tk.Button(buttons, text='⬇ MENOR', command=self.lower,
                                   bg='#7c3aed', fg='white', activebackground='#6d28d9',
                                   font=('Arial', 12, 'bold'), width=12, height=2,
                                   relief='flat', cursor='hand2')
        self.btn_lower.grid(row=0, column=1, padx=5)
        # Crea el botón Correcto para que el jugador confirme el acierto.
        self.btn_correct = tk.Button(buttons, text='✓ CORRECTO', command=self.correct,
                                     bg='#16a34a', fg='white', activebackground='#15803d',
                                     font=('Arial', 12, 'bold'), width=12, height=2,
                                     relief='flat', cursor='hand2')
        self.btn_correct.grid(row=0, column=2, padx=5)
        # Crea y coloca la etiqueta que muestra los intentos y el rango posible.
        self.counter = tk.Label(root, text='', bg=BG, fg=MUTED, font=('Arial', 13))
        self.counter.pack(pady=(4, 15))
        # Coloca los botones para reiniciar o cerrar el juego.
        acciones = tk.Frame(root, bg=BG)
        acciones.pack()

        tk.Button(
            acciones, text='↻  JUGAR DE NUEVO', command=self.restart,
            bg=YELLOW, fg='#111827', font=('Arial', 13, 'bold'),
            padx=18, pady=12, relief='flat', cursor='hand2'
        ).pack(side='left', padx=6)

        tk.Button(
            acciones, text='SALIR DEL JUEGO', command=self.root.destroy,
            bg=PANEL, fg=TEXT, font=('Arial', 13, 'bold'),
            padx=18, pady=12, relief='flat', cursor='hand2'
        ).pack(side='left', padx=6)
        # Muestra la guía de los botones Mayor y Menor.
        tk.Label(root, text='MAYOR: tu número es mayor que mi propuesta.\n'
                            'MENOR: tu número es menor que mi propuesta.',
                 bg=BG, fg=MUTED, font=('Arial', 10), justify='center').pack(pady=19)
        # Inicia la primera partida al abrir el juego.
        self.restart()

    # Calcula la siguiente propuesta, suma un intento y actualiza la pantalla.
    def next_guess(self):
        # La división entera // calcula el punto medio sin decimales.
        self.guess = (self.low + self.high) // 2
        # Incrementa en uno el contador de propuestas.
        self.tries += 1
        self.number.config(text=str(self.guess))
        self.counter.config(text=f'Intentos: {self.tries}  •  Rango posible: {self.low}–{self.high}')
        self.status.config(text='¿Adiviné tu número?', fg=TEXT)

    # Valida el nuevo rango y, si quedan números posibles, genera otra propuesta.
    def update_range(self, low, high):
        if low > high:
            messagebox.showwarning('Respuestas contradictorias',
                'Con las respuestas anteriores ya no queda ningún número posible. '
                'Revisa si pulsaste Mayor o Menor correctamente. Puedes iniciar otra partida.')
            return
        self.low, self.high = low, high
        self.next_guess()

    # Descarta la propuesta y los números inferiores cuando el jugador pulsa Mayor.
    def higher(self):
        self.update_range(self.guess + 1, self.high)

    # Descarta la propuesta y los números superiores cuando el jugador pulsa Menor.
    def lower(self):
        self.update_range(self.low, self.guess - 1)

    # Muestra el resultado del acierto y desactiva los botones de respuesta.
    def correct(self):
        self.prompt.config(text='🏆 ¡LO CONSEGUIMOS!', fg='#86efac')
        self.status.config(text='🎉 ¡CORRECTO!\n¡FELICITACIONES!', fg='#86efac',
                           font=('Arial', 20, 'bold'))
        self.counter.config(text=f'Adiviné el {self.guess} en {self.tries} intento(s).')
        # Recorre los tres botones para cambiar su estado sin repetir instrucciones.
        for button in (self.btn_higher, self.btn_lower, self.btn_correct):
            button.config(state='disabled')

    # Restablece la partida y genera la primera propuesta.
    def restart(self):
        self.low, self.high, self.tries = 1, 100, 0
        self.prompt.config(text='¿Tu número es...?', fg=MUTED)
        self.status.config(font=('Arial', 15, 'bold'))
        # Recorre los tres botones para cambiar su estado sin repetir instrucciones.
        for button in (self.btn_higher, self.btn_lower, self.btn_correct):
            button.config(state='normal')
        self.next_guess()

# Abre la ventana e inicia el juego al ejecutar el archivo.
if __name__ == '__main__':
    root = tk.Tk()
    AdivinaApp(root)
    root.mainloop()
