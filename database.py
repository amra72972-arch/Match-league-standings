import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "football.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            played INTEGER DEFAULT 0,
            wins INTEGER DEFAULT 0,
            draws INTEGER DEFAULT 0,
            losses INTEGER DEFAULT 0,
            goals_for INTEGER DEFAULT 0,
            goals_against INTEGER DEFAULT 0,
            points INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def add_team(name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO teams (name) VALUES (?)", (name,))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def delete_team(team_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM teams WHERE id = ?", (team_id,))
    conn.commit()
    conn.close()

def add_match_result(home_team_id, away_team_id, home_goals, away_goals):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    if home_goals > away_goals:
        h_w, h_d, h_l = 1, 0, 0
        a_w, a_d, a_l = 0, 0, 1
        h_pts, a_pts = 3, 0
    elif home_goals == away_goals:
        h_w, h_d, h_l = 0, 1, 0
        a_w, a_d, a_l = 0, 1, 0
        h_pts, a_pts = 1, 1
    else:
        h_w, h_d, h_l = 0, 0, 1
        a_w, a_d, a_l = 1, 0, 0
        h_pts, a_pts = 0, 3

    cursor.execute("""
        UPDATE teams SET
            played = played + 1,
            wins = wins + ?,
            draws = draws + ?,
            losses = losses + ?,
            goals_for = goals_for + ?,
            goals_against = goals_against + ?,
            points = points + ?
        WHERE id = ?
    """, (h_w, h_d, h_l, home_goals, away_goals, h_pts, home_team_id))

    cursor.execute("""
        UPDATE teams SET
            played = played + 1,
            wins = wins + ?,
            draws = draws + ?,
            losses = losses + ?,
            goals_for = goals_for + ?,
            goals_against = goals_against + ?,
            points = points + ?
        WHERE id = ?
    """, (a_w, a_d, a_l, away_goals, home_goals, a_pts, away_team_id))

    conn.commit()
    conn.close()

def get_standings():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, played, wins, draws, losses, goals_for, goals_against,
               (goals_for - goals_against) as gd, points
        FROM teams
        ORDER BY points DESC, (goals_for - goals_against) DESC, goals_for DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_all_teams():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM teams ORDER BY name")
    rows = cursor.fetchall()
    conn.close()
    return rows