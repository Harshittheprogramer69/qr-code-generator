import tkinter as tk
from qr_generator import generate_qr
from utils import is_url,sanitize_filename
import os
import time
import webbrowser
import pyperclip


class SmartQRApp:
    def __init__(self):
        self.root = tk.Tk()

        self.root.title("Smart QR Generator")
        self.root.geometry("600x400")
        self.root.configure(bg="#1E1E1E")
        self.root.resizable(False, False)
        
        #fonts
        self.title_font = ("Segoe UI", 22, "bold")
        self.subtitle_font = ("Segoe UI", 10)
        self.label_font = ("Segoe UI", 11)
        self.entry_font = ("Segoe UI", 12)

        #main container
        self.main_frame = tk.Frame(
            self.root,
            bg="#1E1E1E"
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        #title
        self.title_label = tk.Label(
            self.main_frame,
            text="Smart QR Generator",
            font=self.title_font,
            bg="#1E1E1E",
            fg="white"
        )

        self.title_label.pack(pady=(0,5))

        #subtitle
        self.subtitle_label = tk.Label(
            self.main_frame,
            text="Generate Qr codes",
            font=self.subtitle_font,
            bg="#1E1E1E",
            fg="#BBBBBB"
        )

        self.subtitle_label.pack(pady=(0,25))

        #label
        self.input_label = tk.Label(
            self.main_frame,
            text="Enter txt or Website URL",
            font=self.label_font,
            bg="#1E1E1E",
            fg="white"
        )

        self.input_label.pack(anchor="w")

        #entry_box
        self.entry = tk.Entry(
            self.main_frame,
            font=self.entry_font,
            bg="#2D2D30",
            fg="white",
            insertbackground="white",
            relief="flat"
        )   

        self.entry.pack(
            fill="x",
            pady=(8,20),
            ipady=8
        )

        self.entry.bind("<Return>", lambda event: self.handle_generate())

        #choice
        self.open_url = tk.BooleanVar(value=True)
        self.copy_text = tk.BooleanVar(value=True)


        #open_checkbox
        self.open_checkbox = tk.Checkbutton(
            self.main_frame,
            text="Open URL automatically",
            variable=self.open_url,
            bg="#1E1E1E",
            fg="white",
            selectcolor="#2D2D30",
            activebackground="#1E1E1E",
            activeforeground="white",
            font=self.label_font
        )

        self.open_checkbox.pack(anchor="w")

        #copy_checkbox
        self.copy_checkbox = tk.Checkbutton(
            self.main_frame,
            text="Copy text to clipboard",
            variable=self.copy_text,
            bg="#1E1E1E",
            fg="white",
            selectcolor="#2D2D30",
            activebackground="#1E1E1E",
            activeforeground="white",
            font=self.label_font

        )

        self.copy_checkbox.pack(anchor="w", pady=(0,20))
        
        #button
        self.generate_button = tk.Button(
            self.main_frame,
            text="Generate QR Code",
            font=("Segoe UI", 12, "bold"),
            bg="#007ACC",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self.handle_generate
        )

        self.generate_button.pack(pady=10)

        #status bar
        self.status = tk.Label(
            self.main_frame,
            text="Status : Ready",
            bg="#1E1E1E",
            fg="#BBBBBB",
            font=("Segoe UI",12)
        )

        self.status.pack(side="bottom",anchor="w",pady=15)

    
    def handle_generate(self):
        text = self.entry.get().strip()

        if not text:
            self.status.config(text="Status: Please enter some text.")
            return

        self.status.config(text="Status: Generating QR...")

        img = generate_qr(text)
        os.makedirs("outputs", exist_ok=True)

        filename = f"outputs/qr_{sanitize_filename(text)}_{int(time.time())}.png"

        img.save(filename)
        os.startfile(os.path.abspath(filename))

        if self.copy_text.get():
            pyperclip.copy(text)

        if self.open_url.get() and is_url(text):
            
            if not text.startswith(("http://", "https://")):
                text = "https://" + text

            webbrowser.open(text)
        if is_url(text):
            self.status.config(text="Website QR generated!")
        else:
            self.status.config(text="Text QR generated!")

        try:
            self.entry.focus_set()
        except tk.TclError:
            pass
        
    def run(self):
        self.root.mainloop()    