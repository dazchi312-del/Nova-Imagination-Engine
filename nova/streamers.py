import csv
import re
import sqlite3
from pybaseball import statcast_pitcher_expected_stats


def clean_yahoo_name(raw_name):
  """Strips Yahoo repetition, status notes, and team abbreviations from player names."""
  if not raw_name:
    return ""

  s = re.sub(r"\s+", " ", raw_name.strip())

  # Match Yahoo's doubled name pattern (e.g., "Cameron Weston Cameron Weston...")
  match = re.match(
      r"^([A-Z\u00C0-\u024F][a-zA-Z\u00C0-\u024F\.\'-]+(?:\s+[A-Z\u00C0-\u024F][a-zA-Z\u00C0-\u024F\.\'-]+)+)\s+\1\b",
      s,
  )
  if match:
    return match.group(1).strip()

  # Fallback: split on ' - ' and remove team/notes
  s = s.split(" - ")[0]
  s = re.sub(
      r"\b(ARI|AZ|ATL|BAL|BOS|CHC|CWS|CIN|CLE|COL|DET|HOU|KC|LAA|LAD|MIA|MIL|MIN|NYM|NYY|ATH|OAK|PHI|PIT|SD|SF|SEA|STL|TB|TEX|TOR|WSH)\b.*$",
      "",
      s,
      flags=re.IGNORECASE,
  ).strip()
  return s


def main():
  print("1. Fetching advanced physics metrics from MLB Statcast...")
  # Fetch Statcast data with a 50 PA threshold for broader coverage
  advanced_stats = statcast_pitcher_expected_stats(2026, 50)

  with sqlite3.connect("waiver_wire.db") as conn:
    cursor = conn.cursor()

    # --- SCHEMA SETUP ---
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS yahoo_waivers (
                name TEXT UNIQUE,
                actual_era REAL,
                ip REAL
            )
        """)

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS statcast_metrics (
                name TEXT UNIQUE,
                xera REAL
            )
        """)

    cursor.execute("DELETE FROM yahoo_waivers")
    cursor.execute("DELETE FROM statcast_metrics")

    # --- INGESTION PHASE: YAHOO ---
    print("2. Loading Yahoo CSV...")
    try:
      with open("yahoo_waivers.csv", "r", encoding="utf-8-sig") as file:
        header_line = ""
        for line in file:
          if "ERA" in line or "era" in line.lower():
            header_line = line
            break

        if not header_line:
          print("Error: Could not find ERA column header in CSV.")
          return

        fieldnames = [f.strip() for f in header_line.split(",")]
        reader = csv.DictReader(file, fieldnames=fieldnames)

        player_col = next(
            (
                f
                for f in fieldnames
                if f and f.strip().lower() in ["player", "pitchers"]
            ),
            None,
        )
        era_col = next((f for f in fieldnames if f and "era" in f.lower()), None)
        ip_col = next((f for f in fieldnames if f and "ip" in f.lower()), None)

        if not player_col or not era_col:
          print(f"Error: Couldn't map columns. Headers found: {fieldnames}")
          return

        for row in reader:
          try:
            era_val = float(row[era_col])
            if era_val == 0.0:
              continue
          except (ValueError, TypeError, KeyError):
            continue

          # Parse Innings Pitched safely
          try:
            ip_val = float(row[ip_col]) if ip_col and row.get(ip_col) else 0.0
          except (ValueError, TypeError):
            ip_val = 0.0

          clean_name = clean_yahoo_name(row.get(player_col, ""))
          if not clean_name:
            continue

          cursor.execute(
              "INSERT OR IGNORE INTO yahoo_waivers (name, actual_era, ip)"
              " VALUES (?, ?, ?)",
              (clean_name, era_val, ip_val),
          )
    except FileNotFoundError:
      print("yahoo_waivers.csv missing!")
      return

    # --- INGESTION PHASE: STATCAST ---
    print("3. Processing and formatting Statcast data...")
    for index, row in advanced_stats.iterrows():
      raw_name = str(row["last_name, first_name"])

      if ", " in raw_name:
        name_parts = raw_name.split(", ")
        clean_name = f"{name_parts[1]} {name_parts[0]}"
      else:
        clean_name = raw_name

      try:
        xera_val = float(row["xera"])
      except (ValueError, KeyError):
        continue

      cursor.execute(
          "INSERT OR IGNORE INTO statcast_metrics (name, xera) VALUES (?, ?)",
          (clean_name, xera_val),
      )

    # --- THE EQUATION ---
    print("\n4. Running the Diamond in the Rough Algorithm...")
    find_hidden_gems(cursor)


def find_hidden_gems(cursor):
  """Finds starting pitchers whose Actual ERA is higher than their Expected ERA (xERA)."""
  query = """
        SELECT 
            w.name, 
            w.actual_era, 
            s.xera, 
            w.ip,
            (w.actual_era - s.xera) AS unluckiness_score
        FROM yahoo_waivers w
        JOIN statcast_metrics s ON w.name = s.name
        WHERE w.actual_era > 1.50 
          AND w.actual_era > s.xera
          AND w.ip >= 25.0
        ORDER BY unluckiness_score DESC
        LIMIT 10
    """

  results = cursor.execute(query).fetchall()

  print("\n=== TOP BUY-LOW WAIVER TARGETS ===")
  print(
      "These pitchers are performing better in Statcast physics than their"
      " Yahoo ERA suggests.\n"
  )

  if not results:
    print(
        "No matches found. Try lowering the IP threshold or sorting Yahoo by"
        " ERA Descending!"
    )

  for row in results:
    # row: (Name, Actual ERA, xERA, IP, Difference)
    print(f"TARGET: {row[0]}")
    print(f"  Innings Pitched: {row[3]:.1f}")
    print(f"  Actual ERA:      {row[1]:.2f}")
    print(f"  xERA:            {row[2]:.2f}")
    print(f"  Unluckiness Score: +{row[4]:.2f}")
    print("-" * 40)


if __name__ == "__main__":
  main()