import sys


def max_code_point(text: str) -> int:
    return max(ord(ch) for ch in text)


def main() -> None:
    samples = ["pep", "cafe", "café", "汉字", "🐍"]
    for text in samples:
        print(
            text,
            "len=",
            len(text),
            "max=U+%04X" % max_code_point(text),
            "size=",
            sys.getsizeof(text),
        )


if __name__ == "__main__":
    main()

