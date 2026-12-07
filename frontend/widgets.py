# frontend/widgets.py
# Small helper functions shared by all the pages, so we do not
# repeat the same code in every file (tables, buttons, search box).

import tkinter as tk
from tkinter import ttk
from datetime import datetime
from theme import *


def setup_styles():
    """Gives the tables and scrollbars the dark F1 look. Called once from main.py."""
    style = ttk.Style()
    style.theme_use("clam")      # 'clam' lets us change colours on a Mac

    style.configure("Treeview", background=CARD_COLOR, fieldbackground=CARD_COLOR,
                    foreground=WHITE_COLOR, rowheight=34, borderwidth=0,
                    bordercolor=CARD_COLOR, lightcolor=CARD_COLOR, darkcolor=CARD_COLOR,
                    font=(FONT_NAME, 12))
    style.configure("Treeview.Heading", background="#2b2b2b", foreground=WHITE_COLOR,
                    font=(FONT_NAME, 11, "bold"), relief="flat", borderwidth=0,
                    padding=(8, 10))
    style.map("Treeview", background=[("selected", RED_COLOR)],
              foreground=[("selected", WHITE_COLOR)])
    style.map("Treeview.Heading", background=[("active", RED_COLOR)])

    style.configure("Vertical.TScrollbar", background="#3a3a3a", troughcolor=PANEL_COLOR,
                    bordercolor=PANEL_COLOR, arrowcolor=WHITE_COLOR,
                    lightcolor="#3a3a3a", darkcolor="#3a3a3a")
    style.map("Vertical.TScrollbar", background=[("active", RED_COLOR)])


def page_title(parent, title, subtitle):
    """Big white title with a grey line under it."""
    tk.Label(parent, text=title, font=(FONT_NAME, 26, "bold"),
             fg=WHITE_COLOR, bg=BG_COLOR).pack(anchor="w")
    tk.Label(parent, text=subtitle, font=(FONT_NAME, 13),
             fg=GREY_COLOR, bg=BG_COLOR).pack(anchor="w", pady=(2, 12))


def format_date(date_text):
    """Changes '2024-03-02' into '02 Mar 2024'."""
    date_object = datetime.strptime(date_text, "%Y-%m-%d")
    return date_object.strftime("%d %b %Y")


def make_button(parent, text, command, color=RED_COLOR):
    """A clickable button. (We use a Label because Mac ignores button colours.)"""
    button = tk.Label(parent, text=text, font=(FONT_NAME, 12, "bold"),
                      fg=WHITE_COLOR, bg=color, padx=18, pady=9, cursor="hand2")
    button.bind("<Button-1>", lambda event: command())
    return button


def make_search_box(parent, hint, on_change):
    """A search row: text box + Clear button + hint.
    on_change is the function that runs every time the text changes.
    Returns the row (frame) and the text variable."""
    row = tk.Frame(parent, bg=BG_COLOR)
    text_variable = tk.StringVar()

    entry = tk.Entry(row, textvariable=text_variable, font=(FONT_NAME, 14), width=30,
                     bg="#242424", fg=WHITE_COLOR, insertbackground=WHITE_COLOR,
                     relief="flat", highlightthickness=2,
                     highlightbackground="#333333", highlightcolor=RED_COLOR)
    entry.pack(side="left", ipady=7)

    clear_button = make_button(row, "Clear", lambda: text_variable.set(""), "#2b2b2b")
    clear_button.pack(side="left", padx=10)

    tk.Label(row, text=hint, font=(FONT_NAME, 11),
             fg=GREY_COLOR, bg=BG_COLOR).pack(side="left", padx=5)

    # every time the text changes, run on_change()
    text_variable.trace_add("write", lambda *args: on_change())
    return row, text_variable


def make_table(parent, columns, widths, centered=()):
    """Makes a table with column headings and a scrollbar.
    columns  = list of heading names
    widths   = list of column widths (pixels)
    centered = names of the columns whose text should be centred
    Returns the frame (to pack) and the table itself."""
    frame = tk.Frame(parent, bg=CARD_COLOR)
    table = ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse")
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)

    for i in range(len(columns)):
        if columns[i] in centered:
            align = "center"
        else:
            align = "w"
        table.heading(columns[i], text=columns[i], anchor=align)
        # minwidth keeps the heading text readable when the window is small
        table.column(columns[i], width=widths[i], minwidth=len(columns[i]) * 9 + 30,
                     anchor=align)

    # alternate row colours make the table easier to read
    table.tag_configure("even", background="#1c1c1c")
    table.tag_configure("odd", background="#232323")
    table.tag_configure("out", foreground="#ff7b72")   # retired / disqualified

    def resize_columns(event):
        """Keeps all columns visible: scales the widths to fit the window."""
        available = event.width - 20              # leave room for the scrollbar
        total = sum(widths)
        for i in range(len(columns)):
            table.column(columns[i], width=int(widths[i] * available / total))
    frame.bind("<Configure>", resize_columns)

    scrollbar.pack(side="right", fill="y")
    table.pack(side="left", fill="both", expand=True)
    return frame, table


def fill_table(table, rows):
    """Removes the old rows and shows the new list of rows."""
    for item in table.get_children():
        table.delete(item)

    for i in range(len(rows)):
        row = rows[i]
        if i % 2 == 0:
            tags = ["even"]
        else:
            tags = ["odd"]
        # show retirements / disqualifications in a different colour
        for value in row:
            if str(value).startswith(("Retired", "Disqualified", "Did not start")):
                tags.append("out")
        table.insert("", "end", values=row, tags=tags)
