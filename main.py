"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = "★☆☆☆☆ The vacuum ate my crumbs, my shed fur, and one (1) dropped meatball, then had the nerve to need emptying — that's MY job, and I do it for free."


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
