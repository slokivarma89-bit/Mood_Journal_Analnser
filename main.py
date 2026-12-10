import json
from datetime import date, datetime, timedelta
from pathlib import Path
from collections import Counter

DATA_FILE = Path(__file__).with_name("journal_data.json")


def load_entries():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Could not read journal_data.json. Starting with an empty journal.")
        return []


def save_entries(entries):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(entries, file, indent=4, ensure_ascii=False)


def detect_sentiment(text):
    try:
        from textblob import TextBlob
        polarity = TextBlob(text).sentiment.polarity
        if polarity > 0.1:
            return "Positive"
        if polarity < -0.1:
            return "Negative"
        return "Neutral"
    except ImportError:
        return "Not available (install TextBlob using: pip install textblob)"


def add_entry(entries):
    print("\n--- Add Daily Journal Entry ---")
    entry_date = input(f"Date (YYYY-MM-DD) [today: {date.today()}]: ").strip()
    if not entry_date:
        entry_date = str(date.today())
    try:
        datetime.strptime(entry_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    try:
        mood = int(input("Mood score (1 = very low, 5 = very good): "))
        if mood < 1 or mood > 5:
            raise ValueError
    except ValueError:
        print("Mood score must be a whole number from 1 to 5.")
        return

    note = input("How was your day? ")
    raw_tags = input("Tags (comma-separated, e.g. study, friends, family): ")
    tags = [tag.strip().lower() for tag in raw_tags.split(",") if tag.strip()]

    entry = {
        "date": entry_date,
        "mood": mood,
        "note": note,
        "tags": tags,
        "detected_sentiment": detect_sentiment(note)
    }

    # Replace an existing entry for the same date instead of duplicating it.
    entries[:] = [item for item in entries if item.get("date") != entry_date]
    entries.append(entry)
    entries.sort(key=lambda item: item.get("date", ""))
    save_entries(entries)
    print(f"Entry saved for {entry_date}. Text sentiment: {entry['detected_sentiment']}")


def weekly_summary(entries):
    today = date.today()
    start = today - timedelta(days=6)
    week_entries = []
    for entry in entries:
        try:
            entry_day = datetime.strptime(entry["date"], "%Y-%m-%d").date()
            if start <= entry_day <= today:
                week_entries.append(entry)
        except (KeyError, ValueError, TypeError):
            continue

    print(f"\n--- Weekly Summary ({start} to {today}) ---")
    if not week_entries:
        print("No entries found for the last 7 days.")
        return

    average = sum(item["mood"] for item in week_entries) / len(week_entries)
    print(f"Entries: {len(week_entries)}")
    print(f"Average mood: {average:.2f} / 5")

    good_tags = Counter()
    bad_tags = Counter()
    for item in week_entries:
        if item.get("mood", 0) >= 4:
            good_tags.update(item.get("tags", []))
        elif item.get("mood", 0) <= 2:
            bad_tags.update(item.get("tags", []))

    print("Most common tags on good days (mood 4–5):")
    print_tags(good_tags)
    print("Most common tags on difficult days (mood 1–2):")
    print_tags(bad_tags)


def print_tags(counter):
    if not counter:
        print("  No tags available.")
        return
    for tag, count in counter.most_common(5):
        print(f"  {tag}: {count}")


def show_entries(entries):
    print("\n--- All Journal Entries ---")
    if not entries:
        print("Your journal is empty.")
        return
    for item in sorted(entries, key=lambda x: x.get("date", ""), reverse=True):
        print(f"\nDate: {item.get('date', 'Unknown')} | Mood: {item.get('mood', '-')}/5")
        print(f"Note: {item.get('note', '')}")
        print(f"Tags: {', '.join(item.get('tags', [])) or 'None'}")
        print(f"Text sentiment: {item.get('detected_sentiment', 'Not recorded')}")


def create_chart(entries):
    if not entries:
        print("No entries available to create a chart.")
        return
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed. Run: pip install -r requirements.txt")
        return

    valid = []
    for item in entries:
        try:
            valid.append((datetime.strptime(item["date"], "%Y-%m-%d").date(),
                          int(item["mood"])))
        except (KeyError, ValueError, TypeError):
            continue
    if not valid:
        print("No valid entries available to chart.")
        return

    valid.sort(key=lambda pair: pair[0])
    dates = [pair[0] for pair in valid]
    moods = [pair[1] for pair in valid]

    plt.figure(figsize=(9, 5))
    plt.plot(dates, moods, marker="o")
    plt.title("Mood Journal - Mood Over Time")
    plt.xlabel("Date")
    plt.ylabel("Mood score (1–5)")
    plt.yticks([1, 2, 3, 4, 5])
    plt.ylim(0.5, 5.5)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=30)
    plt.tight_layout()

    chart_file = Path(__file__).with_name("mood_trend.png")
    plt.savefig(chart_file)
    print(f"Chart saved as: {chart_file}")
    try:
        plt.show()
    except Exception:
        print("Open mood_trend.png from the project folder to view the chart.")
    plt.close()


def main():
    entries = load_entries()
    while True:
        print("\n================================")
        print("       MOOD JOURNAL ANALYSER")
        print("================================")
        print("1. Add daily entry")
        print("2. View weekly summary")
        print("3. View all entries")
        print("4. Create mood trend chart")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_entry(entries)
        elif choice == "2":
            weekly_summary(entries)
        elif choice == "3":
            show_entries(entries)
        elif choice == "4":
            create_chart(entries)
        elif choice == "5":
            print("Thank you for using Mood Journal Analyser!")
            break
        else:
            print("Please enter a valid option from 1 to 5.")


if __name__ == "__main__":
    main()
