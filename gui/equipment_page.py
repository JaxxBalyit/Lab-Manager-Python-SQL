from tkinter import ttk

class EquipmentPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        ttk.Label(self, text="Equipment Page").pack(pady=20)
