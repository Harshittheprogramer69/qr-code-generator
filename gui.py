import tkinter as tk


class SmartQRApp:
    def __init__(self):
        self.root = tk.Tk()

        self.root.title("Smart QR Generator")
        self.root.geometry("600x400")
        self.root.configure(bg="#1E1E1E")
        self.root.resizable(False, False)

    def run(self):
        self.root.mainloop()