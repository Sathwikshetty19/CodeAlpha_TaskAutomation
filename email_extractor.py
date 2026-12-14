import os
import re

PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"


def extract_emails(text):
    # dict.fromkeys removes duplicates and keeps the original order
    return list(dict.fromkeys(re.findall(PATTERN, text)))


def main():
    source = input("Input .txt file: ").strip()
    if not os.path.isfile(source):
        print("File not found.")
        return

    with open(source, encoding="utf-8", errors="ignore") as f:
        emails = extract_emails(f.read())

    with open("emails.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(emails))

    print(f"Found {len(emails)} email(s). Saved to emails.txt")


if __name__ == "__main__":
    main()
