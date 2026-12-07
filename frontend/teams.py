# frontend/teams.py
# TEAMS section: the 10 constructors of 2024.

import tkinter as tk
from theme import *
from backend import database
from frontend.widgets import page_title, make_table, fill_table

COLUMNS = ["Team Name", "Nationality", "Drivers", "Points", "Championship Position"]
WIDTHS = [180, 130, 420, 90, 190]


def show(parent):
    teams = database.get_all_teams()

    page_title(parent, "Teams",
               "2024 Constructors' Championship - all %d teams" % len(teams))

    table_frame, table = make_table(parent, COLUMNS, WIDTHS,
                                    centered=["Points", "Championship Position"])
    table_frame.pack(fill="both", expand=True)
    fill_table(table, teams)

    tk.Label(parent,
             text="Drivers are listed by points scored. Teams that changed drivers "
                  "during the season show every driver who raced for them.",
             font=(FONT_NAME, 11), fg=GREY_COLOR, bg=BG_COLOR
             ).pack(anchor="w", pady=(10, 0))
