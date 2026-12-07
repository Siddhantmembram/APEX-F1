# APEX F1 - Formula 1 Management System (2024)

Desktop dashboard (Python + Tkinter) for the 2024 Formula 1 season.

## Run on macOS
```
cd ~/Desktop/APEX_F1
python3 -m pip install -r requirements.txt
python3 main.py
```
Esc = leave full-screen, F = return to full-screen (F is ignored while typing in a search box).

## Project layout
- main.py          - window, header, sidebar, page switching
- theme.py         - colours and font
- frontend/        - one file per section (+ widgets.py with shared tables/buttons)
- backend/database.py     - the only place the frontend gets data from
- backend/sample_data.py  - real 2024 season data (replaced by Supabase later)

Data: f1db open dataset (github.com/f1db/f1db), checked against the final 2024 standings.
