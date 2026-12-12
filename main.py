import os

LINE = (
    "Your session expired. The 38 fields, the document you uploaded twice, "
    "and the OTP that arrived one second too late are gone. "
    "Log in and start over; the deadline has not moved."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
