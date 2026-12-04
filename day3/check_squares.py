from pathlib import Path

from square_finder.square_finder import find_squares

if __name__ == "__main__":
    rows = Path(__file__).with_name("test.txt").read_text().splitlines()
    print(find_squares(list(map(list, rows))))
