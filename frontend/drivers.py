# frontend/drivers.py
# DRIVERS section: table of all 2024 drivers with a search box.

import tkinter as tk
from theme import *
from backend import database
from frontend.widgets import page_title, make_search_box, make_table, fill_table

COLUMNS = ["Driver Number", "Driver Name", "Nationality", "Team",
           "Points", "Wins", "Podiums", "Championship Position"]
WIDTHS = [130, 200, 140, 170, 80, 70, 90, 190]


def show(parent):
    all_drivers = database.get_all_drivers()     # list of rows from the backend
    count_text = tk.StringVar()

    page_title(parent, "Drivers",
               "2024 Formula 1 World Championship - all drivers who raced this season")

    def update_table():
        """Shows only the drivers that match the search text."""
        search_text = search_text_variable.get().strip().lower()
        matches = []
        for row in all_drivers:
            # search in number, name, nationality and team
            searchable = " ".join(str(value) for value in row[0:4]).lower()
            if search_text in searchable:
                matches.append(row)
        fill_table(table, matches)
        count_text.set("Showing %d of %d drivers" % (len(matches), len(all_drivers)))

    search_row, search_text_variable = make_search_box(
        parent, "Search by name, number, team or nationality", update_table)
    search_row.pack(fill="x", pady=(0, 15))
    tk.Label(search_row, textvariable=count_text, font=(FONT_NAME, 12, "bold"),
             fg=RED_COLOR, bg=BG_COLOR).pack(side="right")

    table_frame, table = make_table(parent, COLUMNS, WIDTHS,
                                    centered=["Driver Number", "Points", "Wins",
                                              "Podiums", "Championship Position"])
    table_frame.pack(fill="both", expand=True)

    update_table()     # fill the table when the page opens
