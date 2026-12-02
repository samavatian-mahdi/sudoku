from pathlib import Path
from random import randint


class PuzzleBank:
    def __init__(self):
        self.bank_path = Path(__file__).resolve().parent / "puzzle-bank"

    def get_puzzle(self, difficulty):
        file_path = self.bank_path / f"{difficulty}.txt"
        file_size = file_path.stat().st_size
        puzzle_count = file_size // 100

        puzzle_number = randint(1, puzzle_count)
        offset = (puzzle_number - 1) *100

        with open(file_path, "rb") as f:
            f.seek(offset)
            value = f.readline()
            value = value.decode("utf-8")
            value = value.split()
            if len(value) < 3:
                return ""
            return value[1]
        