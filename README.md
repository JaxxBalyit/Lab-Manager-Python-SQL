# 🧪 Smart Lab Manager

A **modern desktop application** built with **Python**, **SQLite**, and **Tkinter**, designed to manage laboratory experiments, measurements, and equipment in a clean, scalable, and engineer‑friendly way.

This project focuses on **good software architecture**, realistic data handling, and a GUI that feels like real lab software—not a toy app.

---

## ✨ Features

### 📁 Experiment Management

* Create, list, and delete experiments
* Store metadata: name, date, description
* Persistent storage using SQL

### 📊 Measurement Visualization

* Time‑series measurements linked to experiments
* Embedded **matplotlib** plots inside the GUI
* Smooth, realistic curves with noise (ideal for demos)

### 🔧 Equipment Tracking

* Register lab equipment
* Link equipment to experiments
* Ready for calibration tracking extensions

### 🎨 Modern GUI

* Dark, VS‑Code‑inspired theme using `ttk`
* Page‑based navigation (Experiments / Measurements / Equipment)
* Clean layout with separation of concerns

---

## 🧠 Architecture Overview

The application follows a **modular, page‑based GUI architecture**:

```
lab-manager/
│ main.py
│ database.py
│ lab_manager.db
└─ gui/
   ├─ main_window.py
   ├─ experiment_page.py
   ├─ measurements_page.py
   ├─ equipment_page.py
   └─ style.py
```

### Design Principles

* GUI never talks to SQL directly
* Database logic isolated in `database.py`
* Each GUI page has a single responsibility
* Easy to extend (IoT, plots, exports, auth)

---

## 🗄️ Database Schema

```sql
Experiments(id, name, date, description)
Measurements(id, experiment_id, value, unit, timestamp)
Equipment(id, name, model, calibration_date)
Usage(id, experiment_id, equipment_id)
```

* Fully relational
* Foreign keys enforced
* Cascading deletes

---

## 🚀 Getting Started

### 1️⃣ Requirements

* Python 3.10+
* matplotlib

Install dependencies:

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the App

```bash
python main.py
```

The database is created automatically on first run.

---

## 🧪 Fake Data (Demo Mode)

The project includes a **data seeding function** that generates realistic lab‑style data:

* Exponential convergence (spin coating)
* Thermal stabilization curves
* Voltage ramps with noise

This makes the app immediately presentable for:

* Demos
* Screenshots
* Portfolio reviews

---

## 📈 Example Use Cases

* Physics / engineering lab tracking
* Teaching experiments
* Instrument testing logs
* Prototyping data acquisition software

---

## 🔥 Possible Extensions

* Live ESP32 / Arduino data streaming
* CSV / PDF export
* User authentication
* Calibration warnings
* Web version (Flask / FastAPI + Astro)

The architecture is already prepared for these.

---

## 🎯 Why This Project Matters

This project demonstrates:

* Real SQL usage (not toy lists)
* GUI architecture and navigation
* Embedded scientific plotting
* Clean, maintainable Python design

It is **interview‑ready** and **portfolio‑grade**.

---

## 📜 License

MIT License — use it, modify it, learn from it.

---

Built like lab software should be: **calm, precise, and extensible** ⚙️

---

## 📝 Author

Emmanuel Chávez [@JaxxBalyit](https://github.com/JaxxBalyit)

## Colaboration 👥

If you find this project useful, please consider giving it a star on GitHub. 🌟

Feel free to open an issue or submit a pull request if you have any questions or suggestions to make this project better. 📝