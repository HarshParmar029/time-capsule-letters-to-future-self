"""
capsule.py - Capsule class and helper functions for Mini Project 4: Time Capsule
Course : PWP (Programming with Python) | ICT Sem 3
Student: Harsh Parmar | Enrollment: 92500133012

The unlock date is saved in the file. Every time a capsule is opened, that date is
compared with the CURRENT date, so closing and reopening can never reveal a message early.
"""
import json
import re
from datetime import date, datetime

DATE_FORMAT = "%d-%m-%Y"
DATA_FILE = "capsules.json"


class Capsule:
    """One time capsule: title, message and unlock date."""

    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date          # datetime.date object

    def is_ready(self, today=None):
        today = today or date.today()
        return today >= self.unlock_date        # Ready on or after the unlock date

    def days_remaining(self, today=None):
        today = today or date.today()
        return max((self.unlock_date - today).days, 0)

    def status(self, today=None):
        return "Ready" if self.is_ready(today) else "Locked"

    def date_text(self):
        return self.unlock_date.strftime(DATE_FORMAT)

    def to_dict(self):
        """Dictionary used for saving."""
        return {"title": self.title, "message": self.message, "unlock_date": self.date_text()}

    @classmethod
    def from_dict(cls, data):
        """Build a Capsule from a saved dictionary. Raises ValueError/KeyError if bad."""
        title = str(data["title"]).strip()
        if not title:
            raise ValueError("empty title")
        return cls(title, str(data["message"]), parse_date(data["unlock_date"]))


def parse_date(text):
    """Convert DD-MM-YYYY text to a date. Raises ValueError with a clear message."""
    text = str(text).strip()
    if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", text):
        raise ValueError("Wrong date format. Use DD-MM-YYYY, for example 15-01-2027.")
    try:
        return datetime.strptime(text, DATE_FORMAT).date()
    except ValueError:
        raise ValueError("That date does not exist. Use DD-MM-YYYY, for example 15-01-2027.")


def days_text(days):
    return "1 day" if days == 1 else f"{days} days"


def find_capsule(capsules, title):
    """Search the list with a loop (ignores upper/lower case)."""
    wanted = title.strip().lower()
    for capsule in capsules:
        if capsule.title.lower() == wanted:
            return capsule
    return None


def create_capsule(capsules, title, message, unlock_text, today=None):
    """Validate everything, add the capsule to the list and return it."""
    today = today or date.today()
    title = title.strip()
    if not title:
        raise ValueError("Title cannot be empty.")
    if find_capsule(capsules, title):
        raise ValueError("A capsule with this title already exists.")
    if not message.strip():
        raise ValueError("Message cannot be empty.")
    unlock_date = parse_date(unlock_text)
    if unlock_date < today:
        raise ValueError("Unlock date cannot be in the past.")
    capsule = Capsule(title, message.strip(), unlock_date)
    capsules.append(capsule)
    return capsule


def next_to_unlock(capsules, today=None):
    """Return the locked capsule with the earliest unlock date, or None."""
    best = None
    for capsule in capsules:
        if not capsule.is_ready(today):
            if best is None or capsule.unlock_date < best.unlock_date:
                best = capsule
    return best


def save_capsules(capsules, filename=DATA_FILE):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump([c.to_dict() for c in capsules], f, indent=2, ensure_ascii=False)


def load_capsules(filename=DATA_FILE):
    """Return (list_of_capsules, message). Never crashes on a missing or damaged file."""
    capsules, skipped = [], 0
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return [], f"No saved file '{filename}' found. Starting with no capsules."
    except (json.JSONDecodeError, OSError):
        return [], f"Saved file '{filename}' is damaged or unreadable. Starting fresh."
    if not isinstance(data, list):
        return [], "Saved file has the wrong format. Starting fresh."
    for item in data:
        try:
            capsule = Capsule.from_dict(item)
            if find_capsule(capsules, capsule.title):
                raise ValueError("duplicate")
            capsules.append(capsule)
        except (ValueError, KeyError, TypeError):
            skipped += 1
    msg = f"Loaded {len(capsules)} capsule(s) from '{filename}'."
    return capsules, msg + (f" Skipped {skipped} invalid entry(ies)." if skipped else "")
