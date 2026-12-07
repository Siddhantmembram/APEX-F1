# frontend/statistics.py
# STATISTICS section: Matplotlib bar charts built from Pandas DataFrames.

import tkinter as tk
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import MaxNLocator
from theme import *
from backend import database
from frontend.widgets import page_title, make_button

BAR_COLOR = RED_COLOR           # top 3 bars
OTHER_BAR_COLOR = "#7a1a16"     # all other bars (darker red)
OFF_COLOR = "#2b2b2b"           # colour of a button that is not selected

# The three charts: (button text, key)
CHARTS = [
    ("Driver Points", "drivers"),
    ("Constructor Points", "teams"),
    ("Race Wins", "wins"),
]


def make_dataframes():
    """Puts the data from the backend into Pandas DataFrames."""
    drivers_df = pd.DataFrame(database.get_all_drivers(),
                              columns=["Number", "Driver", "Nationality", "Team",
                                       "Points", "Wins", "Podiums", "Position"])
    teams_df = pd.DataFrame(database.get_all_teams(),
                            columns=["Team", "Nationality", "Drivers", "Points", "Position"])
    return drivers_df, teams_df


def style_axes(ax, title):
    """Dark theme for a chart."""
    ax.set_facecolor(CARD_COLOR)
    ax.set_title(title, color=WHITE_COLOR, fontsize=15, fontweight="bold", loc="left", pad=14)
    ax.tick_params(colors=WHITE_COLOR, labelsize=10)
    for side in ["top", "right"]:
        ax.spines[side].set_visible(False)
    for side in ["left", "bottom"]:
        ax.spines[side].set_color("#555555")
    ax.set_axisbelow(True)


def show(parent):
    drivers_df, teams_df = make_dataframes()
    buttons = {}                        # key -> button, so we can highlight the chosen one
    caption_text = tk.StringVar()

    page_title(parent, "Statistics",
               "Data analysis of the 2024 season using Pandas and Matplotlib")

    # ---------- chart buttons ----------
    button_row = tk.Frame(parent, bg=BG_COLOR)
    button_row.pack(fill="x", pady=(0, 15))

    # the caption is packed at the bottom FIRST so the chart cannot push it out
    tk.Label(parent, textvariable=caption_text, font=(FONT_NAME, 12),
             fg=GREY_COLOR, bg=BG_COLOR).pack(side="bottom", anchor="w", pady=(10, 0))

    chart_area = tk.Frame(parent, bg=CARD_COLOR)
    chart_area.pack(fill="both", expand=True)

    # ---------- the three charts ----------
    def draw_chart(key):
        # remove the old chart
        for widget in chart_area.winfo_children():
            widget.destroy()

        figure = Figure(dpi=100, facecolor=CARD_COLOR, layout="constrained")
        ax = figure.add_subplot(111)

        if key == "drivers":
            data = drivers_df.sort_values("Points", ascending=True)   # biggest bar ends on top
            colors = []
            for i in range(len(data)):
                if i >= len(data) - 3:
                    colors.append(BAR_COLOR)
                else:
                    colors.append(OTHER_BAR_COLOR)
            bars = ax.barh(data["Driver"], data["Points"], color=colors)
            ax.bar_label(bars, padding=4, color=WHITE_COLOR, fontsize=9)
            style_axes(ax, "Drivers' Championship Points - 2024")
            ax.set_xlabel("Points", color=WHITE_COLOR)
            ax.xaxis.grid(True, color="#333333")
            top = drivers_df.loc[drivers_df["Position"] == 1].iloc[0]
            caption_text.set("%s won the Drivers' Championship with %d points."
                             % (top["Driver"], top["Points"]))

        elif key == "teams":
            data = teams_df.sort_values("Points", ascending=True)
            colors = []
            for i in range(len(data)):
                if i >= len(data) - 3:
                    colors.append(BAR_COLOR)
                else:
                    colors.append(OTHER_BAR_COLOR)
            bars = ax.barh(data["Team"], data["Points"], color=colors)
            ax.bar_label(bars, padding=4, color=WHITE_COLOR, fontsize=10)
            style_axes(ax, "Constructors' Championship Points - 2024")
            ax.set_xlabel("Points", color=WHITE_COLOR)
            ax.xaxis.grid(True, color="#333333")
            top = teams_df.loc[teams_df["Position"] == 1].iloc[0]
            caption_text.set("%s won the Constructors' Championship with %d points."
                             % (top["Team"], top["Points"]))

        else:   # race wins
            data = drivers_df[drivers_df["Wins"] > 0].sort_values("Wins", ascending=False)
            bars = ax.bar(data["Driver"], data["Wins"], color=BAR_COLOR, width=0.6)
            ax.bar_label(bars, padding=4, color=WHITE_COLOR, fontsize=11)
            style_axes(ax, "Race Wins by Driver - 2024")
            ax.set_ylabel("Wins", color=WHITE_COLOR)
            ax.yaxis.set_major_locator(MaxNLocator(integer=True))
            ax.yaxis.grid(True, color="#333333")
            caption_text.set("%d different drivers won the %d Grand Prix of 2024 (%d wins in total)."
                             % (len(data), len(database.get_all_races()), data["Wins"].sum()))

        # highlight the selected button
        for button_key in buttons:
            if button_key == key:
                buttons[button_key].config(bg=RED_COLOR)
            else:
                buttons[button_key].config(bg=OFF_COLOR)

        # put the Matplotlib figure inside the Tkinter window
        canvas = FigureCanvasTkAgg(figure, master=chart_area)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    for text, key in CHARTS:
        button = make_button(button_row, text, lambda k=key: draw_chart(k), OFF_COLOR)
        button.pack(side="left", padx=(0, 12))
        buttons[key] = button

    draw_chart("drivers")     # first chart shown when the page opens
