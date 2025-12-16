import tkinter as tk
from tkinter import ttk
from gui.style import apply_style
from gui.experiment_page import ExperimentPage
from gui.measurement_page import MeasurementsPage
from gui.equipment_page import EquipmentPage

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        apply_style(self)

        self.title("Smart Lab Manager")
        self.geometry("800x500")

        self.container = ttk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.pages = {}
        for Page in (ExperimentPage, MeasurementsPage, EquipmentPage):
            page = Page(self.container, self)
            self.pages[Page.__name__] = page
            page.grid(row=0, column=0, sticky="nsew")

        self.create_navbar()
        self.show_page("ExperimentPage")

    def create_navbar(self):
        nav = ttk.Frame(self)
        nav.pack(fill="x")

        for text, page in [
            ("Experiments", "ExperimentPage"),
            ("Measurements", "MeasurementsPage"),
            ("Equipment", "EquipmentPage")
        ]:
            ttk.Button(
                nav,
                text=text,
                command=lambda p=page: self.show_page(p)
            ).pack(side="left", padx=5, pady=5)


    def show_page(self, name):
        self.pages[name].tkraise()
