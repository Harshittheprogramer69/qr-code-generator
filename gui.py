import tkinter as tk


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
            text="Enter Text or URL",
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

    def run(self):
        self.root.mainloop()    