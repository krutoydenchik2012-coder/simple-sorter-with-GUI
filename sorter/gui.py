import customtkinter as ctk
from tkinter import filedialog
import threading

from sorter import sort_folder


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Smart File Sorter")
        self.geometry("700x450")

        self.folder = ""

        # layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # =====================
        # SIDEBAR
        # =====================
        self.sidebar = ctk.CTkFrame(self, width=180, corner_radius=15)
        self.sidebar.grid(row=0, column=0, sticky="ns", padx=10, pady=10)

        title = ctk.CTkLabel(self.sidebar, text="File Sorter", font=("Segoe UI", 20, "bold"))
        title.pack(pady=20)

        self.choose_btn = ctk.CTkButton(
            self.sidebar,
            text="Choose Folder",
            command=self.choose_folder,
            font = ("Segoe UI", 14)
        )
        self.choose_btn.pack(pady=10)

        self.sort_btn = ctk.CTkButton(
            self.sidebar,
            text="Start Sorting",
            command=self.start_sort,
            font = ("Segoe UI", 14)
        )
        self.sort_btn.pack(pady=10)

        self.status = ctk.CTkLabel(self.sidebar, text="● Ready")
        self.status.pack(pady=20)

        # =====================
        # MAIN AREA
        # =====================
        self.main = ctk.CTkFrame(self, corner_radius=15)
        self.main.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.path_label = ctk.CTkLabel(self.main, text="No folder selected")
        self.path_label.pack(pady=10)

        self.progress = ctk.CTkProgressBar(self.main, width=400)
        self.progress.set(0)
        self.progress.pack(pady=10)

        log_title = ctk.CTkLabel(self.main, text="Activity Log")
        log_title.pack()

        self.log_box = ctk.CTkTextbox(self.main, width=450, height=250)
        self.log_box.pack(pady=10)

    # =====================
    # FUNCTIONS
    # =====================

    def choose_folder(self):
        folder = filedialog.askdirectory()

        if folder:
            self.folder = folder
            self.path_label.configure(text=folder)

    def log(self, message):
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")

    # 🔥 плавная анимация прогресса
    def animate_progress(self, target):
        current = self.progress.get()

        if current < target:
            current += 0.02
            self.progress.set(current)
            self.after(10, lambda: self.animate_progress(target))

    def update_progress(self, value):
        self.animate_progress(value)

    def run_sort(self):

        self.status.configure(text="● Sorting...")

        sort_folder(
            self.folder,
            log_callback=self.log,
            progress_callback=self.update_progress
        )

        self.status.configure(text="● Done")
        self.log("Sorting finished")

    def start_sort(self):

        if not self.folder:
            self.log("Please select a folder first")
            return

        self.progress.set(0)
        self.log("Starting sorting...")

        thread = threading.Thread(target=self.run_sort)
        thread.start()


app = App()
app.mainloop()