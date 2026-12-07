# frontend/dashboard.py
# DASHBOARD: statistics cards, latest race and championship highlights.

import tkinter as tk
import pandas as pd
from theme import *
from backend import database
from frontend.widgets import page_title, format_date


def make_card(parent, title, value, note=""):
    """One statistics card: a small box with a big number."""
    card = tk.Frame(parent, bg=CARD_COLOR, padx=20, pady=10)
    tk.Frame(card, bg=RED_COLOR, height=3).pack(fill="x", pady=(0, 6))
    tk.Label(card, text=title, font=(FONT_NAME, 11),
             fg=GREY_COLOR, bg=CARD_COLOR).pack(anchor="w")
    tk.Label(card, text=value, font=(FONT_NAME, 30, "bold"),
             fg=WHITE_COLOR, bg=CARD_COLOR).pack(anchor="w")
    tk.Label(card, text=note, font=(FONT_NAME, 10),
             fg=GREY_COLOR, bg=CARD_COLOR).pack(anchor="w")
    return card


def make_info_box(parent, heading):
    """A dark box with a red heading. Returns the box so we can add text to it."""
    box = tk.Frame(parent, bg=CARD_COLOR, padx=22, pady=12)
    tk.Label(box, text=heading, font=(FONT_NAME, 13, "bold"),
             fg=RED_COLOR, bg=CARD_COLOR).pack(anchor="w", pady=(0, 6))
    return box


def show(parent):
    # ----- get the data from the backend -----
    drivers = database.get_all_drivers()
    teams = database.get_all_teams()
    races = database.get_all_races()

    drivers_df = pd.DataFrame(drivers, columns=["Number", "Driver", "Nationality", "Team",
                                                "Points", "Wins", "Podiums", "Position"])
    champion = drivers_df.loc[drivers_df["Position"] == 1].iloc[0]
    runner_up = drivers_df.loc[drivers_df["Position"] == 2].iloc[0]
    best_team = teams[0]       # teams are stored in championship order
    winners = drivers_df[drivers_df["Wins"] > 0]

    latest_race = races[-1]
    latest_results = database.get_race_results(latest_race[0])

    countries = []
    for race in races:
        if race[2] not in countries:
            countries.append(race[2])

    page_title(parent, "Welcome to APEX F1",
               "Your complete guide to the 2024 Formula 1 World Championship")

    # ----- statistics cards -----
    cards_row = tk.Frame(parent, bg=BG_COLOR)
    cards_row.pack(fill="x")
    card_data = [
        ("TOTAL DRIVERS", str(len(drivers)), "20 cars on the grid"),
        ("TOTAL CONSTRUCTORS", str(len(teams)), "teams in 2024"),
        ("TOTAL GRAND PRIX", str(len(races)), "in %d countries" % len(countries)),
        ("SEASON", "2024", "F1 World Championship"),
    ]
    for i in range(len(card_data)):
        title, value, note = card_data[i]
        card = make_card(cards_row, title, value, note)
        card.grid(row=0, column=i, sticky="nsew", padx=(0, 0 if i == 3 else 15))
        cards_row.columnconfigure(i, weight=1, uniform="cards")

    # ----- latest race (left) and championship highlights (right) -----
    middle = tk.Frame(parent, bg=BG_COLOR)
    middle.pack(fill="x", pady=(14, 0))
    middle.columnconfigure(0, weight=1, uniform="middle")
    middle.columnconfigure(1, weight=1, uniform="middle")

    latest_box = make_info_box(middle, "LATEST RACE")
    latest_box.grid(row=0, column=0, sticky="nsew", padx=(0, 9))
    tk.Label(latest_box, text="Round %d  -  %s" % (latest_race[0], latest_race[1]),
             font=(FONT_NAME, 17, "bold"), fg=WHITE_COLOR, bg=CARD_COLOR).pack(anchor="w")
    tk.Label(latest_box, text="%s, %s   |   %s" %
             (latest_race[3], latest_race[2], format_date(latest_race[4])),
             font=(FONT_NAME, 11), fg=GREY_COLOR, bg=CARD_COLOR).pack(anchor="w", pady=(2, 10))
    for i in range(3):
        row = latest_results[i]       # (position, number, driver, team, laps, time, points)
        tk.Label(latest_box, text="P%s   %s  (%s)   %s" % (row[0], row[2], row[3], row[5]),
                 font=(FONT_NAME, 12), fg=WHITE_COLOR, bg=CARD_COLOR).pack(anchor="w", pady=1)

    highlights_box = make_info_box(middle, "CHAMPIONSHIP HIGHLIGHTS")
    highlights_box.grid(row=0, column=1, sticky="nsew", padx=(9, 0))
    highlights = [
        "Drivers' Champion: %s - %d pts (4th title in a row)"
        % (champion["Driver"], champion["Points"]),
        "Runner-up: %s - %d points" % (runner_up["Driver"], runner_up["Points"]),
        "Constructors' Champion: %s - %d points" % (best_team[0], best_team[3]),
        "Most wins: %s with %d" % (champion["Driver"], champion["Wins"]),
    ]
    for text in highlights:
        tk.Label(highlights_box, text="•  " + text, font=(FONT_NAME, 12), fg=WHITE_COLOR,
                 bg=CARD_COLOR, wraplength=470, justify="left").pack(anchor="w", pady=2)

    # ----- season overview -----
    overview_box = make_info_box(parent, "SEASON OVERVIEW")
    overview_box.pack(fill="x", pady=(14, 0))
    overview = [
        "%d Grand Prix were held in %d countries, from Bahrain on %s to Abu Dhabi on %s."
        % (len(races), len(countries), format_date(races[0][4]), format_date(races[-1][4])),
        "%d drivers raced for %d teams, and %d different drivers won at least one race."
        % (len(drivers), len(teams), len(winners)),
    ]
    for text in overview:
        tk.Label(overview_box, text="•  " + text, font=(FONT_NAME, 12),
                 fg=WHITE_COLOR, bg=CARD_COLOR).pack(anchor="w", pady=2)
