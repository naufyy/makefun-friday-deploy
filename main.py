import os

ENTRY = (
    "I deployed at 4:58 p.m. on Friday; PagerDuty has already RSVP'd "
    "to my weekend, and it's bringing the production database."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
