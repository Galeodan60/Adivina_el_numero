# Importa Tkinter, la biblioteca para crear ventanas y botones.
import tkinter as tk

# Define los colores del fondo, el panel y los textos de la interfaz.
BG = '#07aed8'
PANEL = '#262d37'
TEXT = '#f8fafc'
MUTED = '#ffffff'
YELLOW = '#ffff2c'

# Construye la interfaz gráfica para el avance del proyecto.
class AdivinaApp:
    # Prepara la interfaz y los datos iniciales al crear la aplicación.
    def __init__(self, root):
        # Configura el título, el tamaño y el color de fondo de la ventana principal.
        self.root = root
        root.title('Adivina el número — Avance del proyecto')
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
        self.status = tk.Label(panel, text='Interfaz lista para probar', bg=PANEL, fg=TEXT,
                               font=('Arial', 15, 'bold'), justify='center')
        self.status.pack(pady=(0, 6))
        # Crea el contenedor de los botones de respuesta.
        buttons = tk.Frame(root, bg=BG)
        buttons.pack(pady=22)
        # Conecta los botones con los métodos que procesan las respuestas.
        self.btn_higher = tk.Button(buttons, text='⬆ MAYOR', command=self.higher,
                                    bg='#2563eb', fg='white', activebackground='#1d4ed8',
                                    font=('Arial', 12, 'bold'), width=12, height=2,
                                    relief='flat', cursor='hand2')
        self.btn_higher.grid(row=0, column=0, padx=5)
        self.btn_lower = tk.Button(buttons, text='⬇ MENOR', command=self.lower,
                                   bg='#7c3aed', fg='white', activebackground='#6d28d9',
                                   font=('Arial', 12, 'bold'), width=12, height=2,
                                   relief='flat', cursor='hand2')
        self.btn_lower.grid(row=0, column=1, padx=5)
        self.btn_correct = tk.Button(buttons, text='✓ CORRECTO', command=self.correct,
                                     bg='#16a34a', fg='white', activebackground='#15803d',
                                     font=('Arial', 12, 'bold'), width=12, height=2,
                                     relief='flat', cursor='hand2')
        self.btn_correct.grid(row=0, column=2, padx=5)
        # Reserva la etiqueta para mostrar los intentos y el rango posible.
        self.counter = tk.Label(root, text='', bg=BG, fg=MUTED, font=('Arial', 13))
        self.counter.pack(pady=(4, 15))
        tk.Button(root, text='SALIR DEL JUEGO', command=root.destroy,
                  bg=PANEL, fg=TEXT).pack(pady=8)

        # Genera la primera propuesta al abrir la ventana.
        self.next_guess()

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
        # Si el rango es válido, guarda los límites y calcula otra propuesta.
        if low <= high:
            self.low, self.high = low, high
            self.next_guess()
        else:
            # Evita calcular un número fuera del rango; la alerta avanzada queda pendiente.
            self.status.config(text='No quedan números posibles.', fg=TEXT)

    # Descarta la propuesta y los números inferiores cuando el jugador pulsa Mayor.
    def higher(self):
        self.update_range(self.guess + 1, self.high)

    # Descarta la propuesta y los números superiores cuando el jugador pulsa Menor.
    def lower(self):
        self.update_range(self.low, self.guess - 1)


    # Confirma el acierto y finaliza esta partida.
    def correct(self):
        self.status.config(text='¡Correcto!', fg=TEXT)
        # El bucle for recorre los tres botones y desactiva cada uno.
        for button in (self.btn_higher, self.btn_lower, self.btn_correct):
            button.config(state='disabled')

# Abre la ventana e inicia el ciclo de eventos de Tkinter.
if __name__ == '__main__':
    root = tk.Tk()
    AdivinaApp(root)
    root.mainloop()
