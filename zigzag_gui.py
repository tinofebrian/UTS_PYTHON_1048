import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
import sys

# Coba import pyfiglet, jika belum install beri peringatan
try:
    import pyfiglet
    PYFIGLET_AVAILABLE = True
except ImportError:
    PYFIGLET_AVAILABLE = False

class AnimasiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Super Animator (+Pyfiglet)")
        self.root.geometry("800x600")
        self.root.configure(bg="#2c3e50")

        self.is_running = False
        self.thread = None

        # --- SETUP UI ---
        self.setup_ui()
        
        # Cek instalasi saat start
        if not PYFIGLET_AVAILABLE:
            messagebox.showwarning("Library Missing", "Modul 'pyfiglet' belum terinstall.\nFitur font ASCII Art tidak akan jalan.\n\nSilakan install dengan: pip install pyfiglet")

    def setup_ui(self):
        # Frame Input
        input_frame = tk.Frame(self.root, bg="#34495e", pady=15)
        input_frame.pack(fill="x")

        # 1. Input Teks
        tk.Label(input_frame, text="Teks / Emote:", bg="#34495e", fg="white").grid(row=0, column=0, sticky="w", padx=10)
        self.entry_text = tk.Entry(input_frame, width=25, font=("Consolas", 10))
        self.entry_text.insert(0, "PYTHON")
        self.entry_text.grid(row=0, column=1, padx=5)

        # 2. Pilihan Warna
        tk.Label(input_frame, text="Warna:", bg="#34495e", fg="white").grid(row=0, column=2, padx=5)
        self.combo_warna = ttk.Combobox(input_frame, values=["white", "green", "cyan", "yellow", "magenta", "red"], width=8)
        self.combo_warna.current(2) # Default Cyan
        self.combo_warna.grid(row=0, column=3, padx=5)

        # 3. Pilihan Font Pyfiglet
        tk.Label(input_frame, text="Font Art:", bg="#34495e", fg="white").grid(row=0, column=4, padx=5)
        
        # Daftar font populer di Pyfiglet
        font_list = ["(None)", "standard", "slant", "3-d", "bubble", "digital", "banner3-D", "isometric1"]
        self.combo_font = ttk.Combobox(input_frame, values=font_list, width=12)
        self.combo_font.current(0) # Default None (Animasi Biasa)
        self.combo_font.grid(row=0, column=5, padx=5)

        # 4. Slider Kecepatan
        tk.Label(input_frame, text="Speed:", bg="#34495e", fg="white").grid(row=0, column=6, padx=5)
        self.slider_speed = tk.Scale(input_frame, from_=1, to=10, orient="horizontal", bg="#34495e", fg="white", highlightthickness=0, length=80)
        self.slider_speed.set(5)
        self.slider_speed.grid(row=0, column=7, padx=5)

        # Area Text Output
        self.text_area = scrolledtext.ScrolledText(self.root, width=80, height=25, bg="black", fg="white", font=("Consolas", 8))
        self.text_area.pack(pady=10, padx=10, expand=True, fill="both")
        self.setup_tags()

        # Tombol
        btn_frame = tk.Frame(self.root, bg="#2c3e50")
        btn_frame.pack(pady=10)
        
        self.btn_start = tk.Button(btn_frame, text="MULAI ANIMASI", command=self.start_animation, bg="#27ae60", fg="white", font=("Arial", 10, "bold"), padx=20)
        self.btn_start.pack(side="left", padx=10)

        self.btn_stop = tk.Button(btn_frame, text="STOP", command=self.stop_animation, bg="#c0392b", fg="white", font=("Arial", 10, "bold"), padx=20, state="disabled")
        self.btn_stop.pack(side="left", padx=10)

    def setup_tags(self):
        colors = ["white", "red", "green", "yellow", "cyan", "magenta"]
        for color in colors:
            self.text_area.tag_config(color, foreground=color)

    def start_animation(self):
        if not self.is_running:
            self.is_running = True
            self.btn_start.config(state="disabled")
            self.btn_stop.config(state="normal")
            self.text_area.delete('1.0', tk.END)
            
            self.thread = threading.Thread(target=self.run_logic)
            self.thread.daemon = True
            self.thread.start()

    def stop_animation(self):
        self.is_running = False
        self.btn_start.config(state="normal")
        self.btn_stop.config(state="disabled")
        self.update_text_area("\n... Stopped ...", "white")

    def update_text_area(self, text, color_tag):
        self.text_area.insert(tk.END, text + "\n", color_tag)
        self.text_area.see(tk.END)

    def run_logic(self):
        raw_text = self.entry_text.get()
        warna = self.combo_warna.get()
        selected_font = self.combo_font.get()
        speed = 0.5 / int(self.slider_speed.get()) # Semakin besar slider, delay semakin kecil
        
        # Pisahkan input jadi list frame
        frames = [x.strip() for x in raw_text.split(',') if x.strip()]
        if not frames: frames = ["PYTHON"]

        counter = 0
        
        try:
            while self.is_running:
                current_text = frames[counter % len(frames)]
                
                # --- CABANG LOGIKA ---
                
                # LOGIKA 1: Jika User memilih Font Pyfiglet (Mode Fancy)
                if PYFIGLET_AVAILABLE and selected_font != "(None)":
                    # Generate ASCII Art
                    try:
                        ascii_art = pyfiglet.figlet_format(current_text, font=selected_font)
                    except:
                        ascii_art = f"Font '{selected_font}' not found!"

                    # Animasi: Zig-Zag (Padding Kiri-Kanan)
                    # Kita gerakkan teks art-nya ke kanan lalu ke kiri
                    
                    # Gerak ke Kanan
                    for i in range(0, 15, 2): 
                        if not self.is_running: break
                        indent = " " * i
                        # Tambahkan indentasi ke setiap baris ASCII art
                        indented_art = "\n".join([indent + line for line in ascii_art.split('\n')])
                        
                        self.update_text_area("-" * 40, "white") # Pemisah frame
                        self.update_text_area(indented_art, warna)
                        time.sleep(speed * 2) # Sedikit lebih lambat untuk art besar
                    
                    # Gerak ke Kiri
                    for i in range(15, 0, -2):
                        if not self.is_running: break
                        indent = " " * i
                        indented_art = "\n".join([indent + line for line in ascii_art.split('\n')])
                        
                        self.update_text_area("-" * 40, "white")
                        self.update_text_area(indented_art, warna)
                        time.sleep(speed * 2)

                # LOGIKA 2: Jika Tanpa Pyfiglet (Mode Pola Pyramid Lama)
                else:
                    # Loop Membesar
                    for i in range(1, 15):
                        if not self.is_running: break
                        pola = current_text * i
                        self.update_text_area(pola, warna)
                        time.sleep(speed)
                    
                    # Loop Mengecil
                    for i in range(13, 1, -1):
                        if not self.is_running: break
                        pola = current_text * i
                        self.update_text_area(pola, warna)
                        time.sleep(speed)

                counter += 1

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AnimasiApp(root)
    root.mainloop()