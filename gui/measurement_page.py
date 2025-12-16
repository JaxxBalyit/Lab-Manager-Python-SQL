import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from database import get_experiments, get_measurements


class MeasurementsPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        self.create_widgets()
        self.load_experiments()

    def create_widgets(self):
        top = ttk.Frame(self)
        top.pack(fill="x", padx=10, pady=10)

        ttk.Label(top, text="Experiment").pack(side="left")
        self.exp_combo = ttk.Combobox(top, state="readonly")
        self.exp_combo.pack(side="left", padx=5)
        self.exp_combo.bind("<<ComboboxSelected>>", self.update_plot)

        # --- Matplotlib figure ---
        self.fig = Figure(figsize=(6, 4), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.ax.set_xlabel("Time")
        self.ax.set_ylabel("Value")

        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

    def load_experiments(self):
        self.experiments = get_experiments()
        names = [f"{e['id']} – {e['name']}" for e in self.experiments]
        self.exp_combo["values"] = names
        if names:
            self.exp_combo.current(0)
            self.update_plot()

    def update_plot(self, event=None):
        idx = self.exp_combo.current()
        if idx < 0:
            return

        exp_id = self.experiments[idx]["id"]
        data = get_measurements(exp_id)

        self.ax.clear()
        self.ax.set_title("Measurements")
        self.ax.set_xlabel("Time")
        self.ax.set_ylabel("Value")

        if data:
            values = [row["value"] for row in data]
            times = [row["timestamp"] for row in data]
            self.ax.plot(times, values, marker="o")

        self.fig.tight_layout()
        self.canvas.draw()
