
import sqlite3
import os

# Find our database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "instance", "comics.db")

# These are synthetic test records, not verified published issues.
sample_comics = [
    ("ध्रुव – नमूना कहानी 02", "Dhruva - Sample Story 02", "Dhruva", "Raj Comics", "Super Commando Dhruva", "Dhruva"),
    ("डोगा – नमूना कहानी 03", "Doga - Sample Story 03", "Doga", "Raj Comics", "Doga", "Doga"),
    ("भेड़िया – नमूना कहानी 04", "Bheriya - Sample Story 04", "Bheriya", "Raj Comics", "Bheriya", "Bheriya"),
    ("परमाणु – नमूना कहानी 05", "Parmanu - Sample Story 05", "Parmanu", "Raj Comics", "Parmanu", "Parmanu"),
    ("शक्ति – नमूना कहानी 06", "Shakti - Sample Story 06", "Shakti", "Raj Comics", "Shakti", "Shakti"),
    ("चाचा चौधरी – नमूना कहानी 07", "Chacha Chaudhary - Sample Story 07", "Chacha Chaudhary", "Diamond Comics", "Chacha Chaudhary", "Chacha Chaudhary"),
    ("पिंकी – नमूना कहानी 08", "Pinki - Sample Story 08", "Pinki", "Diamond Comics", "Pinki", "Pinki"),
    ("बिल्लू – नमूना कहानी 09", "Billoo - Sample Story 09", "Billoo", "Diamond Comics", "Billoo", "Billoo"),
    ("श्रीकृष्ण – नमूना कहानी 10", "Shri Krishna - Sample Story 10", "Shri Krishna", "Amar Chitra Katha", "Mythology", "Krishna"),
    ("रामायण – नमूना कहानी 11", "Ramayana - Sample Story 11", "Ramayana", "Amar Chitra Katha", "Mythology", "Rama"),
    ("महाभारत – नमूना कहानी 12", "Mahabharata - Sample Story 12", "Mahabharata", "Amar Chitra Katha", "Mythology", "Arjuna"),
    ("तेनालीराम – नमूना कहानी 13", "Tenali Raman - Sample Story 13", "Tenali Raman", "Amar Chitra Katha", "Folklore", "Tenali Raman"),
    ("विक्रम बेताल – नमूना कहानी 14", "Vikram Betal - Sample Story 14", "Vikram Betal", "Amar Chitra Katha", "Folklore", "Vikram"),
    ("मनोहर – नमूना कहानी 15", "Manohar - Sample Story 15", "Manohar", "Manoj Comics", "Sample Series", "Manohar"),
    ("वीर – नमूना कहानी 16", "Veer - Sample Story 16", "Veer", "Manoj Comics", "Sample Series", "Veer"),
    ("राजकुमार – नमूना कहानी 17", "Rajkumar - Sample Story 17", "Rajkumar", "Manoj Comics", "Sample Series", "Rajkumar"),
    ("नागराज – नमूना कहानी 18", "Nagraj - Sample Story 18", "Nagraj", "Raj Comics", "Nagraj", "Nagraj"),
    ("ध्रुव – नमूना कहानी 19", "Dhruva - Sample Story 19", "Dhruva", "Raj Comics", "Super Commando Dhruva", "Dhruva"),
    ("चाचा चौधरी – नमूना कहानी 20", "Chacha Chaudhary - Sample Story 20", "Chacha Chaudhary", "Diamond Comics", "Chacha Chaudhary", "Chacha Chaudhary"),
]

connection = sqlite3.connect(DATABASE)
connection.execute("PRAGMA foreign_keys = ON")

added = 0
skipped = 0

for comic in sample_comics:

    hindi, english, transliteration, publisher, series, character = comic

    # Avoid inserting the same sample twice
    existing = connection.execute(
        "SELECT comic_id FROM comics WHERE title_hindi = ?",
        (hindi,)
    ).fetchone()

    if existing:
        skipped += 1
        continue

    connection.execute(
        "INSERT OR IGNORE INTO publishers (publisher_name) VALUES (?)",
        (publisher,)
    )

    publisher_id = connection.execute(
        "SELECT publisher_id FROM publishers WHERE publisher_name = ?",
        (publisher,)
    ).fetchone()[0]

    connection.execute("""
        INSERT INTO comics (
            title_hindi, title_english, transliteration,
            publisher_id, series, character
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        hindi, english, transliteration,
        publisher_id, series, character
    ))

    added += 1

connection.commit()

total = connection.execute(
    "SELECT COUNT(*) FROM comics"
).fetchone()[0]

connection.close()

print("Sample data insertion complete!")
print("New records added:", added)
print("Existing records skipped:", skipped)
print("Total comics in database:", total)
