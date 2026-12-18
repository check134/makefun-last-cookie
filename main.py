"""Write the one-line excuse entry."""

LINE = "Santa gets milk, reindeer get carrots, and I live here, so I ate the last Christmas cookie as rent."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
