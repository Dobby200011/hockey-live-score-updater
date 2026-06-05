import requests
import time
import os

API_URL = "https://api.sportapi.io/v1/nhl/scores/live"  # example live endpoint

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def fetch_scores():
    try:
        response = requests.get(API_URL, timeout=10)
        data = response.json()
        return data.get("games", [])
    except Exception as e:
        print("Error fetching data:", e)
        return []

def display_scores(games):
    if not games:
        print("No live games currently.\n")
        return

    print("🏒 LIVE HOCKEY SCORES 🏒\n")
    print("-" * 40)

    for game in games:
        home = game["home"]["team"]
        away = game["away"]["team"]
        home_score = game["home"]["score"]
        away_score = game["away"]["score"]
        status = game.get("status", "unknown")
        period = game.get("period", "-")
        clock = game.get("clock", "-")

        print(f"{away} {away_score}  -  {home_score} {home}")
        print(f"Status: {status} | Period: {period} | Time: {clock}")
        print("-" * 40)

def main():
    while True:
        clear_screen()
        games = fetch_scores()
        display_scores(games)
        time.sleep(30)

if __name__ == "__main__":
    main()
