"""One-line entry for the make.fun bounty "Best One Line of Python".

Running this program writes the entry - a single line of Python -
to /output/entry.txt.
"""

from pathlib import Path

LINE = "__import__('http.server').HTTPServer(('localhost',8000), __import__('http.server').SimpleHTTPRequestHandler).serve_forever()"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
