# frontend/races.py
# RACE CALENDAR section: all 24 Grand Prix with a search box.

import tkinter as tk
from theme import *
from backend import database
from frontend.widgets import (page_title, make_search_box, make_table,
                              fill_table, format_date)

COLUMNS = ["Round", "Grand Prix", "Country", "Circuit", "Race Date"]
WIDTHS = [70, 230, 170, 330, 130]


def show(parent):
    races = database.get_all_races()
    count_text = tk.StringVar()

    page_title(parent, "Race Calendar", "2024 Formula 1 World Championship - 24 Grand Prix")

    def update_table():
        """Shows only the races that match the search text."""
        search_text = search_text_variable.get().strip().lower()
        rows = []
        for race in races:
            # search in Grand Prix name, country and circuit
            searchable = " ".join(str(value) for value in race[1:4]).lower()
            if search_text in searchable:
                # race = (round, name, country, circuit, date, laps)
                rows.append((race[0], race[1], race[2], race[3], format_date(race[4])))
        fill_table(table, rows)
        count_text.set("Showing %d of %d races" % (len(rows), len(races)))

    search_row, search_text_variable = make_search_box(
        parent, "Search by Grand Prix, country or circuit", update_table)
    search_row.pack(fill="x", pady=(0, 15))
    tk.Label(search_row, textvariable=count_text, font=(FONT_NAME, 12, "bold"),
             fg=RED_COLOR, bg=BG_COLOR).pack(side="right")

    table_frame, table = make_table(parent, COLUMNS, WIDTHS,
                                    centered=["Round", "Race Date"])
    table_frame.pack(fill="both", expand=True)

    update_table()
