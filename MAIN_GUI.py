# THIS IS THE MAIN FILE FOR THE GUI OPTION

import ctypes
try:
    # Enhances GUI clarity on high-DPI displays
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import platform
import getpass
import threading
import time
import csv
import random
from datetime import datetime

# -------------------- Sample settings (from GUI_MAIN.py) --------------------
WINDOWS_SAMPLE = [
    "Ensure 'Enforce password history' is set to '24 or more password(s)'",
    "Ensure 'Maximum password age' is set to '90 days, but not 0'",
    "Ensure 'Minimum password length' is set to '12 or more character(s)'",
    "Ensure 'Password must meet complexity requirements' is set to 'Enabled'",
    "Ensure 'Account lockout threshold' is set to '5 or fewer invalid logon attempt(s), but not 0'",
    "Ensure 'User Account Control: Admin Approval Mode for the Built-in Administrator account' is set to 'Enabled'",
    "Ensure 'Windows Firewall: Private: Firewall state' is set to 'On (recommended)'",
    "Ensure 'Configure SMB v1 server' is set to 'Disabled'",
    "Ensure 'Audit Process Creation' is set to include 'Success'",
    "Ensure 'Configure Microsoft Defender Application Guard clipboard settings: Clipboard behaviour setting' is set to 'Enabled: Enable clipboard operation from an isolated session to the host'",
]

LINUX_SAMPLE = [
    "Ensure /tmp is a separate partition",
    "Ensure nodev option set on /tmp partition",
    "Ensure nosuid option set on /tmp partition",
    "Ensure noexec option set on /tmp partition",
    "Ensure bootloader password is set",
    "Ensure address space layout randomization is enabled",
    "Ensure ptrace_scope is restricted",
    "Ensure cron daemon is enabled and active",
    "Ensure ip forwarding is disabled",
    "Ensure auditd service is enabled and active",
]

SETTING_INFO = {
    WINDOWS_SAMPLE[0]: "Prevents reuse of previous passwords to reduce risk of credential replay.",
    WINDOWS_SAMPLE[2]: "Longer minimum password length increases entropy against brute-force attacks.",
    "Ensure /tmp is a separate partition": "Isolating /tmp limits scope of exploits that write to temporary storage.",
    "Ensure bootloader password is set": "Protects boot configuration from unauthorized modification at boot time.",
    "Ensure auditd service is enabled and active": "Collects system events for forensic and compliance purposes.",
}

# -------------------- Helper functions --------------------
def now_str():
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

# -------------------- Main Application --------------------
class OsifyApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Osify")
        self.geometry("1180x760")
        self.minsize(1000, 650)
        self.configure(bg="#0f1720")
        self.style = ttk.Style(self)
        self._set_theme()
        self.selected_settings = {}  # mapping setting -> tk.IntVar()
        self.current_os_full = platform.system() + " " + platform.release()
        self.user_name = getpass.getuser()
        self.audit_results = []  # list of tuples (setting, before, after, status)
        self.snapshots = []
        self._build_ui()
        self.after(1000, self._update_time)

    def _set_theme(self):
        try:
            self.style.theme_use('clam')
        except:
            pass
        self.colors = {
            "bg": "#151E28",
            "panel": "#061019",
            "card": "#0f1520",
            "text": "#f4f7fa",
            "muted": "#a3b1c6",
            "accent": "#3b82f6",
            "success": "#27ae60",
            "danger": "#e11d48",
            "highlight": "#60a5fa",
        }
        self.style.configure("TFrame", background=self.colors["bg"])
        self.style.configure("Card.TFrame", background=self.colors["card"], relief="flat")
        self.style.configure("Sidebar.TFrame", background=self.colors["panel"])
        self.style.configure("Header.TLabel", background=self.colors["card"], foreground=self.colors["text"], font=("Segoe UI", 22, "bold"))
        self.style.configure("Sub.TLabel", background=self.colors["card"], foreground=self.colors["muted"], font=("Segoe UI", 11))
        self.style.configure("Accent.TButton", background=self.colors["accent"], foreground=self.colors["bg"], font=("Segoe UI", 11, "bold"))
        self.style.map("Accent.TButton", background=[("active", self.colors["highlight"])])
        
        # Style for sidebar buttons
        self.style.configure("Outline.TButton", background=self.colors["card"], foreground=self.colors["text"], relief="solid", borderwidth=1, bordercolor=self.colors["muted"])
        self.style.map("Outline.TButton", background=[("active", self.colors["panel"])], bordercolor=[("active", self.colors["highlight"])])

        # Dedicated style for hardening level buttons to allow highlighting
        self.style.configure("Level.TButton", background=self.colors["card"], foreground=self.colors["text"], relief="solid", borderwidth=1, bordercolor=self.colors["muted"])
        self.style.map("Level.TButton",
            background=[
                ("active", self.colors["panel"]),
                ("selected", self.colors["accent"]) # Highlight background when selected
            ],
            foreground=[
                ("selected", self.colors["panel"]) # Change text color for contrast when selected
            ],
            bordercolor=[
                ("active", self.colors["highlight"]),
                ("selected", self.colors["highlight"])
            ]
        )

        self.style.configure("TCheckbutton", background=self.colors["card"], foreground=self.colors["text"])
        self.style.configure("Info.TButton", borderwidth=1, relief="solid", padding=4, background=self.colors["card"], foreground=self.colors["muted"])
        self.style.map("Info.TButton", background=[("active", self.colors["highlight"])])
        
        self.style.configure("TProgressbar", troughcolor=self.colors["panel"], background=self.colors["success"], thickness=14)


    def _build_ui(self):
        # Sidebar
        sidebar = ttk.Frame(self, style="Sidebar.TFrame", width=240)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        ttk.Label(sidebar, text="Osify", style="Header.TLabel", anchor="center").pack(pady=(18,2))
        ttk.Label(sidebar, text="Main Menu", style="Sub.TLabel", anchor="center").pack(pady=(0,12),fill="x")

        self.nav_var = tk.StringVar(value="home")
        nav_items = [("Home","home"),("Check Current Settings","check"),("Rollback","rollback"),("Past Changes / Logs","logs"),("Export Logs","export"),("Settings","settings")]
        for t,v in nav_items:
            rb = ttk.Radiobutton(sidebar, text=t, value=v, variable=self.nav_var, style="Outline.TButton", command=self._on_nav)
            rb.pack(fill="x", padx=12, pady=6)

        # Top bar
        topbar = ttk.Frame(self, style="Card.TFrame")
        topbar.place(x=260, y=12, relwidth=1, height=72, width=-270)
        label = tk.Label(topbar, text="Osify", bg=self.colors["card"], fg=self.colors["text"], font=("Segoe UI", 32, "bold"))
        label.pack(side="left", padx=(12,6))
        ttk.Label(topbar, text="Simplify. Harden. Secure.", style="Sub.TLabel").pack(side="left", padx=(6,8))

        # system info on right
        info_frame = ttk.Frame(topbar, style="Card.TFrame")
        info_frame.pack(side="right", padx=12)
        self.os_lbl = ttk.Label(info_frame, text=f"OS: {self.current_os_full}    User: {self.user_name}    Time: {now_str()}", style="Sub.TLabel", anchor='e')
        # self.user_lbl = ttk.Label(info_frame, text=f"", style="Sub.TLabel", anchor='e')
        # self.time_lbl = ttk.Label(info_frame, text=f"", style="Sub.TLabel", anchor='e')
        self.os_lbl.pack(fill='x')
        # self.user_lbl.pack(fill='x')
        # self.time_lbl.pack(fill='x')
        
        # Main content area frame
        self.main_content = ttk.Frame(self, style="bg.TFrame")
        self.main_content.place(x=260, y=98, relwidth=1, relheight=1, width=-260, height=-98)

        self._render_home_view()
        self._populate_settings_list()
        self._render_settings()

    def _render_home_view(self):
        # Clear main content area
        for widget in self.main_content.winfo_children():
            widget.destroy()

        # Main card
        self.main_card = ttk.Frame(self.main_content, style="Card.TFrame")
        self.main_card.pack(fill="both", expand=True, padx=(10, 20), pady=(0, 20))

        # Left column: Level selection
        left_col = ttk.Frame(self.main_card, style="Card.TFrame")
        left_col.pack(side="left", fill="y", padx=10, pady=10)
        ttk.Label(left_col, text="Hardening Levels", style="Sub.TLabel").pack(anchor="nw", padx=12, pady=(8,6))
        self.level_var = tk.StringVar(value="Basic")
        for lvl in ["Basic", "Moderate", "Strict", "Custom"]:
            # Use the new "Level.TButton" style here
            b = ttk.Radiobutton(left_col, text=lvl, value=lvl, variable=self.level_var, style="Level.TButton", command=self._on_level_change)
            b.pack(fill="x", padx=12, pady=10)

        # Center area for settings list
        center = ttk.Frame(self.main_card, style="Card.TFrame")
        center.pack(side="left", fill="both", expand=True, pady=10)
        
        ttk.Label(center, text="Select settings to apply", style="Header.TLabel").pack(anchor="nw", padx=12, pady=(8,6))
        
        # search bar
        search_fr = ttk.Frame(center, style="Card.TFrame")
        search_fr.pack(fill="x", padx=12, pady=(8,4))
        ttk.Label(search_fr, text="Search:", style="Sub.TLabel").pack(side="left", padx=(0,8))
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_fr, textvariable=self.search_var, width=24)
        search_entry.pack(side="left", padx=4, pady=2, fill="x", expand=True)
        search_entry.bind("<KeyRelease>", self._render_settings)

        # scrollable settings panel
        canvas_container = ttk.Frame(center, style="Card.TFrame")
        canvas_container.pack(fill="both", expand=True, padx=12, pady=8)
        self.settings_canvas = tk.Canvas(canvas_container, bg=self.colors["card"], highlightthickness=0)
        vsb = ttk.Scrollbar(canvas_container, orient="vertical", command=self.settings_canvas.yview)
        self.settings_canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.settings_canvas.pack(side="left", fill="both", expand=True)
        self.settings_frame = ttk.Frame(self.settings_canvas, style="Card.TFrame")
        self.canvas_window = self.settings_canvas.create_window((0,0), window=self.settings_frame, anchor="nw")
        
        self.settings_frame.bind("<Configure>", self._on_frame_configure)
        self.settings_canvas.bind("<Configure>", self._on_canvas_configure)
        
        # Bottom row for actions
        bottom_row = ttk.Frame(self.main_card, style="Card.TFrame")
        bottom_row.pack(side="bottom", fill="x", padx=10, pady=10)
        self.counter_lbl = ttk.Label(bottom_row, text="Selected: 0 / 0", style="Sub.TLabel")
        self.counter_lbl.pack(side="left", padx=12)
        ttk.Button(bottom_row, text="Apply Selected", style="Accent.TButton", command=self._apply_selected).pack(side="right", padx=12)
        ttk.Button(bottom_row, text="Select All", style="Outline.TButton", command=self._select_all).pack(side="right", padx=(0,12))

    def _on_frame_configure(self, event=None):
        self.settings_canvas.configure(scrollregion=self.settings_canvas.bbox("all"))

    def _on_canvas_configure(self, event=None):
        self.settings_canvas.itemconfig(self.canvas_window, width=event.width)

    def _update_time(self):
        # time_lbl wasn't created earlier; update the existing OS/info label instead
        try:
            if hasattr(self, "os_lbl") and self.os_lbl.winfo_exists():
                self.os_lbl.config(
                    text=f"OS: {getattr(self, 'current_os_full', '')}    User: {getattr(self, 'user_name', '')}    Time: {now_str()}"
                )
        except Exception:
            # Prevent GUI from crashing if label not present or update fails
            pass
        self.after(1000, self._update_time)

    def _on_nav(self):
        sel = self.nav_var.get()
        if sel == "home":
            self._render_home_view()
            self._render_settings()
        elif sel == "check":
            self._render_home_view()
            self._on_level_change()
        elif sel == "rollback":
            self._show_rollback()
        elif sel == "logs":
            self._show_logs()
        elif sel == "export":
            self._export_all_logs()
        elif sel == "settings":
            messagebox.showinfo("Settings", "No settings available in mock mode.")

    def _on_level_change(self):
        self._render_settings()

    def _populate_settings_list(self):
        combined = WINDOWS_SAMPLE + LINUX_SAMPLE
        for s in combined:
            self.selected_settings[s] = tk.IntVar(value=0)

    def _filter_items(self):
        q = self.search_var.get().strip().lower()
        lvl = self.level_var.get()
        items = []
        if lvl == "Basic":
            items = WINDOWS_SAMPLE if platform.system().lower() == "windows" else LINUX_SAMPLE
        elif lvl == "Moderate":
            items = (WINDOWS_SAMPLE + LINUX_SAMPLE)[:10]
        else: # Strict or Custom
            items = WINDOWS_SAMPLE + LINUX_SAMPLE
        if q:
            items = [i for i in items if q in i.lower()]
        return items

    def _clear_view(self):
        for w in self.main_content.winfo_children():
            w.destroy()

    def _render_settings(self, event=None):
        if not hasattr(self, 'settings_frame') or not self.settings_frame.winfo_exists():
            return 
        for w in self.settings_frame.winfo_children():
            w.destroy()
        items = self._filter_items()
        
        # Calculate wraplength based on canvas width if available
        try:
            wraplength = self.settings_canvas.winfo_width() - 80
        except:
            wraplength = 600

        for item in items:
            row = ttk.Frame(self.settings_frame, style="Card.TFrame")
            row.pack(fill="x", padx=12, pady=6)
            var = self.selected_settings.get(item)
            cb = ttk.Checkbutton(row, variable=var, style="TCheckbutton", command=self._update_counter)
            cb.pack(side="left", padx=(6,8))
            lbl = ttk.Label(row, text=item, style="Sub.TLabel", wraplength=wraplength, justify="left")
            lbl.pack(side="left", fill="x", expand=True)
            info_btn = ttk.Button(row, text="ℹ️", style="Info.TButton", width=2, command=lambda it=item: self._show_info(it))
            info_btn.pack(side="right", padx=8)
        self.settings_canvas.yview_moveto(0)
        self._update_counter()

    def _update_counter(self):
        items = self._filter_items()
        selected = sum(1 for s in items if self.selected_settings.get(s, tk.IntVar()).get() == 1)
        if hasattr(self, 'counter_lbl') and self.counter_lbl.winfo_exists():
            self.counter_lbl.config(text=f"Selected: {selected} / {len(items)}")

    def _select_all(self):
        for s in self._filter_items():
            self.selected_settings[s].set(1)
        self._update_counter()

    def _show_info(self, item):
        info = SETTING_INFO.get(item, "No additional information available in mock mode.")
        win = tk.Toplevel(self)
        win.title("Setting information")
        win.transient(self)
        win.grab_set()
        win.geometry("520x220")
        win.configure(bg=self.colors["bg"])
        ttk.Label(win, text=item, style="Header.TLabel", background=self.colors["bg"], wraplength=480).pack(padx=12, pady=(12,6))
        ttk.Label(win, text=info, style="Sub.TLabel", background=self.colors["bg"], wraplength=480).pack(padx=12, pady=(0,12))
        ttk.Button(win, text="Close", style="Outline.TButton", command=win.destroy).pack(pady=12)

    def _apply_selected(self):
        items = [s for s, v in self.selected_settings.items() if v.get() == 1 and s in self._filter_items()]
        if not items:
            messagebox.showwarning("No selection", "Please select one or more settings to apply.")
            return
        if not messagebox.askyesno("Confirm", f"Apply {len(items)} selected settings? This is a mock action. Proceed?"):
            return
        self._start_progress_view(items)

    def _start_progress_view(self, items):
        self._clear_view()
        frame = ttk.Frame(self.main_content, style="Card.TFrame")
        frame.pack(fill="both", expand=True, padx=(10, 20), pady=(0, 20))

        ttk.Label(frame, text="Applying selected settings", style="Header.TLabel").pack(pady=(18,2))
        ttk.Label(frame, text=f"{len(items)} settings to apply", style="Sub.TLabel").pack(pady=(0,18))
        
        prog = ttk.Progressbar(frame, style="TProgressbar", orient="horizontal", mode="determinate", length=760, maximum=len(items))
        prog.pack(pady=(6,12), padx=20)
        
        log_box = tk.Text(frame, bg=self.colors["panel"], fg=self.colors["text"], height=12, width=96, state="disabled", font=("Consolas", 10), bd=0, padx=8, pady=8)
        log_box.pack(padx=20, pady=(6,20), fill="both", expand=True)

        self.audit_results = []

        def append_log(line, color_tag=None):
            log_box.configure(state="normal")
            if color_tag:
                if color_tag not in log_box.tag_names():
                    log_box.tag_configure(color_tag, foreground=self.colors.get(color_tag, self.colors["text"]))
                log_box.insert("end", line + "\n", color_tag)
            else:
                log_box.insert("end", line + "\n")
            log_box.see("end")
            log_box.configure(state="disabled")

        def worker():
            total_time = 8.0
            per_item_delay = total_time / max(1, len(items))
            for idx, item in enumerate(items, start=1):
                append_log(f"[{idx}/{len(items)}] Applying: {item} ...")
                time.sleep(per_item_delay * 0.9)
                
                if random.random() < 0.10: # Simulate a 10% failure rate
                    status, icon, color_tag = "Failed", "❌", "danger"
                else:
                    status, icon, color_tag = "Success", "✅", "success"
                
                self.audit_results.append((item, "mock_previous", "mock_applied", status))
                append_log(f"[{idx}/{len(items)}] {item} ... {icon} {status}", color_tag)
                prog.step(1)
                time.sleep(per_item_delay * 0.1)

            self.snapshots.append({"timestamp": datetime.now().isoformat(), "items": items.copy()})
            self.after(800, self._render_summary)

        threading.Thread(target=worker, daemon=True).start()

    def _render_summary(self):
        self._clear_view()
        frame = ttk.Frame(self.main_content, style="Card.TFrame")
        frame.pack(fill="both", expand=True, padx=(10, 20), pady=(0, 20))

        ttk.Label(frame, text="Audit Summary", style="Header.TLabel").pack(anchor="w", padx=12, pady=(18, 6))

        cols = ("Setting", "Previous", "Current", "Status")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=18)
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=250, anchor="w")
        tree.pack(fill="both", expand=True, padx=12, pady=6)
        
        for r in self.audit_results:
            tree.insert("", "end", values=r)

        btn_frame = ttk.Frame(frame, style="Card.TFrame")
        btn_frame.pack(fill="x", padx=12, pady=8)
        
        ttk.Button(btn_frame, text="Export Audit Report", style="Accent.TButton", command=self._export_report).pack(side="right", padx=6)
        ttk.Button(btn_frame, text="Return to Home", style="Outline.TButton", command=self._on_nav).pack(side="right", padx=6)

        for key in self.selected_settings:
            self.selected_settings[key].set(0)
        
    def _export_report(self):
        if not self.audit_results:
            messagebox.showwarning("No results", "No audit results available to export.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV","*.csv")], initialfile=f"Osify_report_{datetime.now().strftime('%Y%m%d')}.csv")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Setting","Previous Value","Current Value","Status"])
                writer.writerows(self.audit_results)
            messagebox.showinfo("Export Successful", f"Audit report exported to: {path}")
        except IOError as e:
            messagebox.showerror("Export Failed", f"Could not write to file:\n{e}")

    def _show_rollback(self):
        self._clear_view()
        frame = ttk.Frame(self.main_content, style="Card.TFrame")
        frame.pack(fill="both", expand=True, padx=(10, 20), pady=(0, 20))
        
        ttk.Label(frame, text="Rollback Snapshots", style="Header.TLabel").pack(anchor="nw", padx=12, pady=(18,6))
        
        list_frame = ttk.Frame(frame, style="Card.TFrame")
        list_frame.pack(fill="both", expand=True, padx=12, pady=8)
        lst = tk.Listbox(list_frame, bg=self.colors["panel"], fg=self.colors["text"], bd=0, highlightthickness=0, font=("Segoe UI", 11), selectbackground=self.colors["accent"])
        lst.pack(side="left", fill="both", expand=True)
        vsb = ttk.Scrollbar(list_frame, orient="vertical", command=lst.yview)
        vsb.pack(side="right", fill="y")
        lst.config(yscrollcommand=vsb.set)

        if not self.snapshots:
            lst.insert("end", " No snapshots available. Apply some settings first.")
        else:
            for s in self.snapshots:
                lst.insert("end", f" {s['timestamp']} - Applied {len(s['items'])} settings")
        
        def do_rollback():
            try:
                sel = lst.get(lst.curselection())
                if messagebox.askyesno("Confirm Rollback", f"Perform mock rollback to selected snapshot?\n\n{sel.strip()}"):
                    messagebox.showinfo("Rollback", "Mock rollback completed.")
            except tk.TclError:
                messagebox.showwarning("Selection Required", "Please select a snapshot from the list to roll back.")
        
        ttk.Button(frame, text="Rollback to Selected", style="Accent.TButton", command=do_rollback).pack(padx=12, pady=12, anchor="e")

    def _show_logs(self):
        messagebox.showinfo("Logs", "Past Changes / Logs (mock). This feature is not yet implemented.")

    def _export_all_logs(self):
        messagebox.showinfo("Export Logs", "Export all logs (mock). This feature is not yet implemented.")


def GUI():
    app = OsifyApp()
    app.mainloop()