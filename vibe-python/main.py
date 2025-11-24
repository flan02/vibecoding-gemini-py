import tkinter as tk
import math

# --- CONFIGURACIÓN DE COLORES (VIBE: NEON DARK) ---
COLOR_FONDO = "#1e1e2e"       # Fondo oscuro tipo VS Code
COLOR_TEXTO = "#cdd6f4"       # Texto claro
COLOR_PRIMARIO = "#89b4fa"    # Azul neón suave
COLOR_SECUNDARIO = "#f38ba8"  # Rojo suave para detener
COLOR_CIRCULO = "#313244"     # Fondo del círculo de progreso

class FocusApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Focus Vibe Timer")
        self.root.geometry("400x500")
        self.root.config(bg=COLOR_FONDO)
        self.root.resizable(False, False)

        # Variables de estado
        self.timer_running = False
        self.work_time = 25 * 60  # 25 minutos en segundos
        self.time_left = self.work_time
        self.timer_id = None

        # --- INTERFAZ (UI) ---
        
        # Título
        self.title_label = tk.Label(root, text="FOCUS MODE", font=("Courier New", 24, "bold"), 
                                    bg=COLOR_FONDO, fg=COLOR_PRIMARIO)
        self.title_label.pack(pady=30)

        # Canvas para el círculo de progreso
        self.canvas = tk.Canvas(root, width=220, height=220, bg=COLOR_FONDO, highlightthickness=0)
        self.canvas.pack()
        
        # Dibujar circulo de fondo
        self.canvas.create_oval(10, 10, 210, 210, outline=COLOR_CIRCULO, width=8)
        
        # Texto del tiempo en el centro
        self.timer_text = self.canvas.create_text(110, 110, text="25:00", fill=COLOR_TEXTO, 
                                                  font=("Courier New", 35, "bold"))

        # Botones de control
        self.btn_frame = tk.Frame(root, bg=COLOR_FONDO)
        self.btn_frame.pack(pady=40)

        self.start_btn = tk.Button(self.btn_frame, text="INICIAR", command=self.start_timer,
                                   font=("Arial", 12, "bold"), bg=COLOR_PRIMARIO, fg=COLOR_FONDO,
                                   width=10, relief="flat", activebackground=COLOR_TEXTO)
        self.start_btn.grid(row=0, column=0, padx=10)

        self.reset_btn = tk.Button(self.btn_frame, text="REINICIAR", command=self.reset_timer,
                                   font=("Arial", 12, "bold"), bg=COLOR_SECUNDARIO, fg=COLOR_FONDO,
                                   width=10, relief="flat", activebackground=COLOR_TEXTO)
        self.reset_btn.grid(row=0, column=1, padx=10)

    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.title_label.config(text="TRABAJANDO...", fg=COLOR_PRIMARIO)
            self.count_down()

    def reset_timer(self):
        self.root.after_cancel(self.timer_id) if self.timer_id else None
        self.timer_running = False
        self.time_left = self.work_time
        self.title_label.config(text="FOCUS MODE", fg=COLOR_PRIMARIO)
        self.canvas.itemconfig(self.timer_text, text="25:00")
        self.start_btn.config(state="normal")

    def count_down(self):
        if self.timer_running and self.time_left > 0:
            count_min = math.floor(self.time_left / 60)
            count_sec = self.time_left % 60
            
            # Formato 00:00
            if count_sec < 10:
                count_sec = f"0{count_sec}"
            
            self.canvas.itemconfig(self.timer_text, text=f"{count_min}:{count_sec}")
            
            self.time_left -= 1
            self.timer_id = self.root.after(1000, self.count_down)
        elif self.time_left == 0:
            self.timer_running = False
            self.title_label.config(text="¡TIEMPO!", fg=COLOR_SECUNDARIO)

if __name__ == "__main__":
    root = tk.Tk()
    app = FocusApp(root)
    root.mainloop()