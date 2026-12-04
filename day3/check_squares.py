import sys
from pathlib import Path

from square_finder.square_finder import find_squares

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("test.txt")
    rows = path.read_text().splitlines()
    print(find_squares(list(map(list, rows))))
