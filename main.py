#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import shutil
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path

DEFAULT_FILE = Path.home() / "AppData" / "LocalLow" / "IronGate" / "Valheim" / "serverlist_local"
DEFAULT_BACKUP = Path.home() / "AppData" / "LocalLow" / "IronGate" / "Valheim" / "serverlist_local.bak"

class ValheimRecentCleaner(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Valheim - Limpiador de servidores recientes")
        self.geometry("760x430")
        self.minsize(700, 380)
        self.configure(bg="#111827")

        self.file_var = tk.StringVar(value=str(DEFAULT_FILE))
        self.backup_var = tk.StringVar(value=str(DEFAULT_BACKUP))
        self.status_var = tk.StringVar(value="Listo.")
        self.size_var = tk.StringVar(value="-")

        self.build_ui()
        self.refresh_info()

    def build_ui(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure("TFrame", background="#111827")
        style.configure("Card.TFrame", background="#1f2937")
        style.configure("TLabel", background="#111827", foreground="#e5e7eb")
        style.configure("Card.TLabel", background="#1f2937", foreground="#e5e7eb")
        style.configure("Head.TLabel", background="#111827", foreground="#ffffff", font=("Segoe UI", 16, "bold"))
        style.configure("Muted.TLabel", background="#111827", foreground="#9ca3af")
        style.configure("TButton", padding=8)
        style.configure("Accent.TButton", padding=10)

        container = ttk.Frame(self, padding=16)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Valheim - Servidores recientes", style="Head.TLabel").pack(anchor="w")
        ttk.Label(
            container,
            text="Este archivo contiene la lista local de servidores recientes. La forma más segura de limpiarlo es hacer backup y vaciarlo.",
            style="Muted.TLabel",
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=(4, 14))

        card = ttk.Frame(container, style="Card.TFrame", padding=14)
        card.pack(fill="x", pady=(0, 12))

        ttk.Label(card, text="Archivo objetivo", style="Card.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Entry(card, textvariable=self.file_var).grid(row=1, column=0, sticky="ew", pady=(4, 8))
        ttk.Button(card, text="Buscar...", command=self.browse_file).grid(row=1, column=1, padx=(8, 0))

        ttk.Label(card, text="Backup", style="Card.TLabel").grid(row=2, column=0, sticky="w")
        ttk.Entry(card, textvariable=self.backup_var).grid(row=3, column=0, sticky="ew", pady=(4, 8))
        ttk.Button(card, text="Guardar como...", command=self.browse_backup).grid(row=3, column=1, padx=(8, 0))

        ttk.Label(card, text="Tamaño actual", style="Card.TLabel").grid(row=4, column=0, sticky="w")
        ttk.Label(card, textvariable=self.size_var, style="Card.TLabel").grid(row=5, column=0, sticky="w", pady=(4, 0))

        card.columnconfigure(0, weight=1)

        buttons = ttk.Frame(container)
        buttons.pack(fill="x", pady=(0, 12))

        ttk.Button(buttons, text="Refrescar info", command=self.refresh_info).pack(side="left")
        ttk.Button(buttons, text="Crear backup", command=self.create_backup).pack(side="left", padx=8)
        ttk.Button(buttons, text="Vaciar archivo", command=self.clear_file, style="Accent.TButton").pack(side="left")
        ttk.Button(buttons, text="Eliminar archivo", command=self.delete_file).pack(side="left", padx=8)
        ttk.Button(buttons, text="Restaurar backup", command=self.restore_backup).pack(side="left")

        info = tk.Text(container, height=10, bg="#020617", fg="#22c55e", insertbackground="#22c55e", bd=0, relief="flat")
        info.pack(fill="both", expand=True)
        self.log_box = info
        self.log("Aplicación iniciada.")
        self.log(f"Ruta por defecto: {DEFAULT_FILE}")

        status = ttk.Frame(container)
        status.pack(fill="x", pady=(8, 0))
        ttk.Label(status, textvariable=self.status_var, style="Muted.TLabel").pack(anchor="w")

    def log(self, text):
        self.log_box.insert("end", text + "\n")
        self.log_box.see("end")

    def browse_file(self):
        path = filedialog.askopenfilename(title="Seleccionar serverlist_local")
        if path:
            self.file_var.set(path)
            self.refresh_info()

    def browse_backup(self):
        path = filedialog.asksaveasfilename(title="Guardar backup como", initialfile="serverlist_local.bak")
        if path:
            self.backup_var.set(path)

    def refresh_info(self):
        target = Path(self.file_var.get())
        if target.exists():
            try:
                size = target.stat().st_size
                self.size_var.set(f"{size} bytes")
                self.status_var.set("Archivo encontrado.")
                self.log(f"[INFO] Archivo encontrado: {target} ({size} bytes)")
            except Exception as e:
                self.size_var.set("Error")
                self.status_var.set(str(e))
                self.log(f"[ERROR] {e}")
        else:
            self.size_var.set("No existe")
            self.status_var.set("Archivo no encontrado.")
            self.log(f"[WARN] No existe: {target}")

    def create_backup(self):
        target = Path(self.file_var.get())
        backup = Path(self.backup_var.get())

        if not target.exists():
            messagebox.showerror("Error", "No existe el archivo objetivo.")
            return

        try:
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup)
            self.status_var.set("Backup creado correctamente.")
            self.log(f"[OK] Backup creado: {backup}")
            messagebox.showinfo("Correcto", f"Backup creado:\n{backup}")
        except Exception as e:
            self.status_var.set(f"Error al crear backup: {e}")
            self.log(f"[ERROR] {e}")
            messagebox.showerror("Error", str(e))

    def ensure_backup(self):
        target = Path(self.file_var.get())
        backup = Path(self.backup_var.get())

        if not target.exists():
            raise FileNotFoundError("No existe el archivo objetivo.")

        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(target, backup)
        self.log(f"[OK] Backup automático creado: {backup}")

    def clear_file(self):
        target = Path(self.file_var.get())
        if not target.exists():
            messagebox.showerror("Error", "No existe el archivo objetivo.")
            return

        if not messagebox.askyesno("Confirmar", "¿Vaciar el archivo de servidores recientes?"):
            return

        try:
            self.ensure_backup()
            target.write_bytes(b"")
            self.status_var.set("Archivo vaciado correctamente.")
            self.log(f"[OK] Archivo vaciado: {target}")
            self.refresh_info()
            messagebox.showinfo("Correcto", "El archivo fue vaciado correctamente.")
        except Exception as e:
            self.status_var.set(f"Error al vaciar: {e}")
            self.log(f"[ERROR] {e}")
            messagebox.showerror("Error", str(e))

    def delete_file(self):
        target = Path(self.file_var.get())
        if not target.exists():
            messagebox.showerror("Error", "No existe el archivo objetivo.")
            return

        if not messagebox.askyesno("Confirmar", "¿Eliminar el archivo completo? Valheim debería regenerarlo luego."):
            return

        try:
            self.ensure_backup()
            target.unlink()
            self.status_var.set("Archivo eliminado correctamente.")
            self.log(f"[OK] Archivo eliminado: {target}")
            self.refresh_info()
            messagebox.showinfo("Correcto", "El archivo fue eliminado.")
        except Exception as e:
            self.status_var.set(f"Error al eliminar: {e}")
            self.log(f"[ERROR] {e}")
            messagebox.showerror("Error", str(e))

    def restore_backup(self):
        target = Path(self.file_var.get())
        backup = Path(self.backup_var.get())

        if not backup.exists():
            messagebox.showerror("Error", "No existe el archivo de backup.")
            return

        if not messagebox.askyesno("Confirmar", "¿Restaurar el backup sobre el archivo actual?"):
            return

        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(backup, target)
            self.status_var.set("Backup restaurado correctamente.")
            self.log(f"[OK] Backup restaurado: {backup} -> {target}")
            self.refresh_info()
            messagebox.showinfo("Correcto", "Backup restaurado correctamente.")
        except Exception as e:
            self.status_var.set(f"Error al restaurar: {e}")
            self.log(f"[ERROR] {e}")
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    app = ValheimRecentCleaner()
    app.mainloop()
