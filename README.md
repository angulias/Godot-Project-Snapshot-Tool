# Godot Project Snapshot Tool

A simple, safe and portable tool to generate a readable snapshot of your Godot project structure and scripts.

## ✨ Features

* Detects Godot projects automatically (`.godot` folder required)
* Generates a Markdown snapshot of your project
* Lists:

  * Project folders
  * Project files
  * Script contents (`.gd`, `.tscn`, `project.godot`)
* Ignores:

  * Build/export folders
  * Cache files
  * IDE files
  * External dependencies (`node_modules`, `venv`, etc.)

---

## 📦 Installation

1. Download the files:

   * `make_snapshot.py`
   * `make_snapshot.bat`

2. Place them in the root of your Godot project:

```
MyGodotProject/
├── .godot/
├── project.godot
├── make_snapshot.py
└── make_snapshot.bat
```

---

## ▶️ Usage (Windows)

Double click:

```
make_snapshot.bat
```

---

## 🐧 Usage (Linux / macOS)

Run:

```
python3 make_snapshot.py
```

---

## 📁 Output

A new folder will be created:

```
snapshots/
```

Inside:

```
snapshot_YYYY-MM-DD_HH-MM.md
```

---

## 📄 Snapshot Includes

* Project root path
* Timestamp
* Top-level directories
* Full file list
* Contents of:

  * `.gd` scripts
  * `.tscn` scenes
  * `project.godot`

---

## 🚫 Ignored Content

The tool automatically ignores:

* `.git`, `.godot`, `.import`, `.mono`
* `build`, `dist`, `bin`, `out`
* `.vs`, `.idea`, `.vscode`
* `node_modules`, `venv`
* temporary and generated files

---

## ⚠️ Requirements

* Python 3 installed
* Windows users:

  * Make sure Python is added to PATH

Download Python:
https://www.python.org/downloads/