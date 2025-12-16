import tkinter as tk
from tkinter import ttk, messagebox
from database import init_db, add_experiment, get_experiments, delete_experiment

class ExperimentPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        init_db()
        self.create_widgets()
        self.refresh()

    def create_widgets(self):
        form = ttk.LabelFrame(self, text="New Experiment")
        form.pack(fill="x", padx=10, pady=10)

        self.name = ttk.Entry(form, width=25)
        self.date = ttk.Entry(form, width=15)
        self.desc = ttk.Entry(form, width=50)

        ttk.Label(form, text="Name").grid(row=0, column=0)
        self.name.grid(row=0, column=1)

        ttk.Label(form, text="Date").grid(row=0, column=2)
        self.date.grid(row=0, column=3)

        ttk.Label(form, text="Description").grid(row=1, column=0)
        self.desc.grid(row=1, column=1, columnspan=3)

        ttk.Button(form, text="Add", command=self.add).grid(row=2, column=3)

        self.tree = ttk.Treeview(
            self,
            columns=("id", "name", "date", "description"),
            show="headings"
        )
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col.capitalize())
        self.tree.pack(fill="both", expand=True, padx=10)

        ttk.Button(self, text="Delete Selected",
                   command=self.delete).pack(pady=5)

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for exp in get_experiments():
            self.tree.insert("", "end", values=tuple(exp))

    def add(self):
        if not self.name.get() or not self.date.get():
            messagebox.showerror("Error", "Name and date required")
            return
        add_experiment(self.name.get(), self.date.get(), self.desc.get())
        self.refresh()

    def delete(self):
        sel = self.tree.selection()
        if sel:
            exp_id = self.tree.item(sel[0])["values"][0]
            delete_experiment(exp_id)
            self.refresh()
