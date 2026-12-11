import os

LETTER = (
    "Hey. I heard about the trade, and I know that sick feeling \u2014 the one where "
    "you replay the click a hundred times and wish you could take it back. "
    "I have been there too. Here is the one thing I wish someone had told me then: "
    "never put in money you need to live on, because the moment you do, fear starts "
    "making every decision for you. The money is gone, but the lesson is yours now, "
    "and it is worth more than the trade ever was. You are not stupid; you are just early "
    "in learning something hard. Take a breath, step away from the charts for a week, "
    "and when you come back, start small and write your rules down first. "
    "I am here if you want to talk it through."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(LETTER)} characters")


if __name__ == "__main__":
    main()
