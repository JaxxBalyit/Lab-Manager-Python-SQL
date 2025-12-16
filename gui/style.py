from tkinter import ttk

def apply_style(root):
    style = ttk.Style(root)
    style.theme_use("clam")  # modern, flat

    style.configure(
        "TFrame",
        background="#1e1e1e"
    )

    style.configure(
        "TLabel",
        background="#1e1e1e",
        foreground="#eaeaea",
        font=("Segoe UI", 10)
    )

    style.configure(
        "TButton",
        font=("Segoe UI", 10),
        padding=6
    )

    style.configure(
        "Treeview",
        background="#252526",
        foreground="white",
        rowheight=25,
        fieldbackground="#252526",
        borderwidth=0
    )

    style.map(
        "Treeview",
        background=[("selected", "#007acc")]
    )

    style.configure(
        "Treeview.Heading",
        font=("Segoe UI", 10, "bold"),
        background="#333333",
        foreground="white"
    )