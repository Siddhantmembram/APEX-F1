# main.py
# APEX F1 - Formula 1 Management System (2024)
# Run this file to start the application:  python3 main.py

import tkinter as tk
from theme import *
from frontend import dashboard, drivers, teams, races, results, statistics
from frontend.widgets import setup_styles

# ---------- Navigation menu: (button text, module to show) ----------
MENU_ITEMS = [
    ("Dashboard", dashboard),
    ("Drivers", drivers),
    ("Teams", teams),
    ("Race Calendar", races),
    ("Race Results", results),
    ("Statistics", statistics),
]

menu_labels = {}      # dictionary: menu name -> its label widget
current_page = {"name": ""}   # remembers which page is open


# ---------- Functions ----------
def exit_fullscreen(event=None):
    """Escape key: leave full-screen mode."""
    root.attributes("-fullscreen", False)
    root.geometry("1280x760")


def enter_fullscreen(event=None):
    """F key: go back to full-screen mode."""
    # do nothing if the user is typing in a search box (so "Ferrari" works!)
    if root.focus_get() is not None and root.focus_get().winfo_class() == "Entry":
        return
    root.attributes("-fullscreen", True)


def show_page(name):
    """Clears the content area and shows the chosen section."""
    # remove everything currently in the content area
    for widget in content.winfo_children():
        widget.destroy()

    # find the module that matches the name and draw it
    for item_name, module in MENU_ITEMS:
        if item_name == name:
            module.show(content)

    # highlight the active menu item
    current_page["name"] = name
    for item_name in menu_labels:
        if item_name == name:
            menu_labels[item_name].config(bg=RED_COLOR, fg=WHITE_COLOR)
        else:
            menu_labels[item_name].config(bg=PANEL_COLOR, fg=GREY_COLOR)


def on_enter(event, name):
    """Mouse moves over a menu item."""
    if name != current_page["name"]:
        menu_labels[name].config(bg=HOVER_COLOR, fg=WHITE_COLOR)


def on_leave(event, name):
    """Mouse leaves a menu item."""
    if name != current_page["name"]:
        menu_labels[name].config(bg=PANEL_COLOR, fg=GREY_COLOR)


# ---------- Main window ----------
root = tk.Tk()
root.title("APEX F1 - Formula 1 Management System (2024)")
root.configure(bg=BG_COLOR)
root.geometry("1280x760")
root.minsize(1100, 650)
root.attributes("-fullscreen", True)
setup_styles()          # dark theme for tables and scrollbars
root.bind("<Escape>", exit_fullscreen)
root.bind("<f>", enter_fullscreen)

# ---------- Top header ----------
header = tk.Frame(root, bg=PANEL_COLOR, height=80)
header.pack(side="top", fill="x")
header.pack_propagate(False)

tk.Label(header, text="APEX", font=(FONT_NAME, 30, "bold"),
         fg=RED_COLOR, bg=PANEL_COLOR).pack(side="left", padx=(30, 0))
tk.Label(header, text="F1", font=(FONT_NAME, 30, "bold"),
         fg=WHITE_COLOR, bg=PANEL_COLOR).pack(side="left", padx=(8, 0))
tk.Label(header, text="2024 SEASON OVERVIEW", font=(FONT_NAME, 14, "bold"),
         fg=GREY_COLOR, bg=PANEL_COLOR).pack(side="right", padx=30)

# thin red line under the header
tk.Frame(root, bg=RED_COLOR, height=3).pack(side="top", fill="x")

# ---------- Left sidebar ----------
sidebar = tk.Frame(root, bg=PANEL_COLOR, width=250)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(sidebar, text="MENU", font=(FONT_NAME, 11, "bold"),
         fg=GREY_COLOR, bg=PANEL_COLOR).pack(anchor="w", padx=25, pady=(30, 10))

# a for loop creates the six menu items
# (we use Labels instead of Buttons because Mac ignores button colours)
for item_name, module in MENU_ITEMS:
    label = tk.Label(sidebar, text="   " + item_name, font=(FONT_NAME, 15),
                     fg=GREY_COLOR, bg=PANEL_COLOR, anchor="w",
                     padx=15, pady=14, cursor="hand2")
    label.pack(fill="x", padx=12, pady=2)
    label.bind("<Button-1>", lambda event, n=item_name: show_page(n))
    label.bind("<Enter>", lambda event, n=item_name: on_enter(event, n))
    label.bind("<Leave>", lambda event, n=item_name: on_leave(event, n))
    menu_labels[item_name] = label

tk.Label(sidebar, text="Press ESC to exit full-screen\nPress F to return",
         font=(FONT_NAME, 10), fg=GREY_COLOR, bg=PANEL_COLOR, justify="left"
         ).pack(side="bottom", anchor="w", padx=25, pady=25)

# ---------- Main content area ----------
content = tk.Frame(root, bg=BG_COLOR, padx=35, pady=24)
content.pack(side="left", fill="both", expand=True)

# show the dashboard when the app starts
show_page("Dashboard")

root.mainloop()
