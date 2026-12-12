import os

LINE = (
    "Your session expired, taking the 38 unsaved fields, the document you "
    "uploaded twice, and the OTP that arrived one second late. "
    "Log in and start over. The deadline did not expire."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
