
# ==========================================================
# APEX F1 - FORMULA 1 MANAGEMENT SYSTEM (2024)
# FILE: backend/database.py
# PURPOSE: Connect Tkinter frontend with Supabase database
# ==========================================================

import os
from supabase import create_client
from dotenv import load_dotenv


# ==========================================================
# 1. LOAD SUPABASE CONFIGURATION
# ==========================================================

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY")

supabase = None
DATABASE_ERROR = None


# ==========================================================
# 2. CREATE SUPABASE CONNECTION
# ==========================================================

def get_connection():
    global supabase, DATABASE_ERROR

    if supabase is not None:
        return supabase

    if not SUPABASE_URL or not SUPABASE_ANON_KEY:
        DATABASE_ERROR = "Supabase credentials are missing."
        print(DATABASE_ERROR)
        return None

    try:
        supabase = create_client(
            SUPABASE_URL,
            SUPABASE_ANON_KEY
        )

        DATABASE_ERROR = None
        print("APEX F1: Supabase client created successfully.")

        return supabase

    except Exception as error:
        DATABASE_ERROR = str(error)
        print("Database connection failed:", error)
        return None


# ==========================================================
# 3. GET ALL TEAMS
# ==========================================================

def get_all_teams():
    db = get_connection()

    if db is None:
        return []

    try:
        teams = db.table("teams").select("*").execute().data
        drivers = db.table("drivers").select("*").execute().data

        team_drivers = {}

        for driver in drivers:
            team_id = driver.get("team_id")

            if team_id is not None:
                if team_id not in team_drivers:
                    team_drivers[team_id] = []

                team_drivers[team_id].append(
                    driver["driver_name"]
                )

        rows = []

        for team in teams:
            rows.append((
                team["team_name"],
                team["nationality"],
                ", ".join(team_drivers.get(team["team_id"], [])),
                team.get("points", 0),
                team.get("championship_position", 0)
            ))

        rows.sort(key=lambda row: row[4] or 999)

        return rows

    except Exception as error:
        print("Error fetching teams:", error)
        return []


# ==========================================================
# 4. GET ALL DRIVERS
# ==========================================================

def get_all_drivers():
    db = get_connection()

    if db is None:
        return []

    try:
        drivers = db.table("drivers").select("*").execute().data
        teams = db.table("teams").select("*").execute().data

        team_names = {
            team["team_id"]: team["team_name"]
            for team in teams
        }

        rows = []

        for driver in drivers:
            rows.append((
                driver["driver_number"],
                driver["driver_name"],
                driver["nationality"],
                team_names.get(driver["team_id"], "Unknown"),
                driver.get("points", 0),
                driver.get("wins", 0),
                driver.get("podiums", 0),
                driver.get("championship_position", 0)
            ))

        rows.sort(key=lambda row: row[7] or 999)

        return rows

    except Exception as error:
        print("Error fetching drivers:", error)
        return []


# ==========================================================
# 5. GET ALL RACES
# ==========================================================

def get_all_races():
    db = get_connection()

    if db is None:
        return []

    try:
        races = db.table("races").select("*").execute().data

        rows = []

        for race in races:
            rows.append((
                race.get("round_number", 0),
                race["grand_prix"],
                race["country"],
                race["circuit"],
                race["race_date"],
                race.get("laps", 0)
            ))

        rows.sort(key=lambda row: row[0] or 999)

        return rows

    except Exception as error:
        print("Error fetching races:", error)
        return []


# ==========================================================
# 6. GET RACE RESULTS
# ==========================================================

def get_race_results(round_number):
    db = get_connection()

    if db is None:
        return []

    try:
        race_data = (
            db.table("races")
            .select("race_id")
            .eq("round_number", round_number)
            .execute()
            .data
        )

        if not race_data:
            return []

        race_id = race_data[0]["race_id"]

        results = (
            db.table("race_results")
            .select("*")
            .eq("race_id", race_id)
            .execute()
            .data
        )

        drivers = db.table("drivers").select("*").execute().data
        teams = db.table("teams").select("*").execute().data

        driver_data = {
            driver["driver_id"]: driver
            for driver in drivers
        }

        team_names = {
            team["team_id"]: team["team_name"]
            for team in teams
        }

        rows = []

        for result in results:
            driver = driver_data.get(result["driver_id"])

            if driver is None:
                continue

            team_id = result.get("team_id")

            if team_id is None:
                team_id = driver.get("team_id")

            rows.append((
                result["position"],
                driver["driver_number"],
                driver["driver_name"],
                team_names.get(team_id, "Unknown"),
                result["laps"],
                result["time_or_status"],
                result["points"]
            ))

        rows.sort(
            key=lambda row: (
                0, int(row[0])
            ) if str(row[0]).isdigit() else (1, 999)
        )

        return rows

    except Exception as error:
        print("Error fetching race results:", error)
        return []


# ==========================================================
# 7. CHECK DATABASE STATUS
# ==========================================================

def get_database_status():
    db = get_connection()

    if db is None:
        return False

    try:
        db.table("teams").select("team_id").limit(1).execute()
        return True

    except Exception as error:
        print("Database status check failed:", error)
        return False


# ==========================================================
# END OF APEX F1 DATABASE MODULE
# ==========================================================
