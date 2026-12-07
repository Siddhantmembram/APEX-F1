# frontend/results.py
# RACE RESULTS section: pick a Grand Prix on the left,
# see its podium and full classification on the right.

import tkinter as tk
from tkinter import ttk
from theme import *
from backend import database
from frontend.widgets import page_title, make_table, fill_table, format_date

COLUMNS = ["Position", "Driver Number", "Driver", "Team", "Laps", "Time / Retired", "Points"]
WIDTHS = [95, 140, 170, 160, 60, 230, 70]


def make_podium_card(parent, place):
    """A small card for P1 / P2 / P3. Returns the card and its 3 text labels."""
    card = tk.Frame(parent, bg=CARD_COLOR, padx=15, pady=10)
    tk.Frame(card, bg=RED_COLOR, height=3).pack(fill="x", pady=(0, 8))
    tk.Label(card, text=place, font=(FONT_NAME, 11, "bold"),
             fg=RED_COLOR, bg=CARD_COLOR).pack(anchor="w")
    name_label = tk.Label(card, text="", font=(FONT_NAME, 15, "bold"),
                          fg=WHITE_COLOR, bg=CARD_COLOR)
    name_label.pack(anchor="w")
    team_label = tk.Label(card, text="", font=(FONT_NAME, 11),
                          fg=GREY_COLOR, bg=CARD_COLOR)
    team_label.pack(anchor="w")
    time_label = tk.Label(card, text="", font=(FONT_NAME, 11),
                          fg=GREY_COLOR, bg=CARD_COLOR)
    time_label.pack(anchor="w")
    return card, [name_label, team_label, time_label]


def show(parent):
    races = database.get_all_races()

    page_title(parent, "Race Results",
               "Select a Grand Prix from the list to see its race classification")

    body = tk.Frame(parent, bg=BG_COLOR)
    body.pack(fill="both", expand=True)

    # ---------- LEFT: list of Grand Prix ----------
    left = tk.Frame(body, bg=CARD_COLOR, width=235)
    left.pack(side="left", fill="y", padx=(0, 20))
    left.pack_propagate(False)

    tk.Label(left, text="GRAND PRIX", font=(FONT_NAME, 12, "bold"),
             fg=RED_COLOR, bg=CARD_COLOR).pack(anchor="w", padx=15, pady=(15, 8))

    list_frame = tk.Frame(left, bg=CARD_COLOR)
    list_frame.pack(fill="both", expand=True, padx=(10, 0), pady=(0, 10))
    race_list = tk.Listbox(list_frame, font=(FONT_NAME, 13), bg=CARD_COLOR,
                           fg=WHITE_COLOR, selectbackground=RED_COLOR,
                           selectforeground=WHITE_COLOR, activestyle="none",
                           highlightthickness=0, borderwidth=0, exportselection=False)
    list_scroll = ttk.Scrollbar(list_frame, orient="vertical", command=race_list.yview)
    race_list.configure(yscrollcommand=list_scroll.set)
    list_scroll.pack(side="right", fill="y")
    race_list.pack(side="left", fill="both", expand=True)

    for race in races:
        # race = (round, name, country, circuit, date, laps)
        race_list.insert("end", "%02d    %s" % (race[0], race[1].replace(" Grand Prix", "")))

    # ---------- RIGHT: race information, podium and table ----------
    right = tk.Frame(body, bg=BG_COLOR)
    right.pack(side="left", fill="both", expand=True)

    title_label = tk.Label(right, text="", font=(FONT_NAME, 20, "bold"),
                           fg=WHITE_COLOR, bg=BG_COLOR)
    title_label.pack(anchor="w")
    details_label = tk.Label(right, text="", font=(FONT_NAME, 12),
                             fg=GREY_COLOR, bg=BG_COLOR)
    details_label.pack(anchor="w", pady=(2, 12))

    podium_row = tk.Frame(right, bg=BG_COLOR)
    podium_row.pack(fill="x", pady=(0, 15))
    podium_labels = []     # the text labels of the three podium cards
    for i in range(3):
        card, labels = make_podium_card(podium_row, "P%d" % (i + 1))
        card.grid(row=0, column=i, sticky="nsew", padx=(0, 0 if i == 2 else 15))
        podium_row.columnconfigure(i, weight=1, uniform="podium")
        podium_labels.append(labels)

    table_frame, table = make_table(right, COLUMNS, WIDTHS,
                                    centered=["Position", "Driver Number", "Laps", "Points"])
    table_frame.pack(fill="both", expand=True)

    # ---------- what happens when a race is chosen ----------
    def show_race(event=None):
        selected = race_list.curselection()
        if len(selected) == 0:
            return
        race = races[selected[0]]
        results = database.get_race_results(race[0])

        title_label.config(text="Round %d  -  %s" % (race[0], race[1]))
        details_label.config(text="%s, %s   |   %s   |   %d laps" %
                             (race[3], race[2], format_date(race[4]), race[5]))

        # fill the three podium cards from the first three rows
        # row = (position, number, driver, team, laps, time, points)
        for i in range(3):
            row = results[i]
            if i == 0:
                third_line = row[5]                 # winner's race time
            else:
                third_line = row[5] + " behind winner"
            podium_labels[i][0].config(text=row[2])
            podium_labels[i][1].config(text=row[3])
            podium_labels[i][2].config(text=third_line)

        fill_table(table, results)

    race_list.bind("<<ListboxSelect>>", show_race)

    # open the page with the first race already selected
    race_list.selection_set(0)
    show_race()
