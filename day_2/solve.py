from pathlib import Path
from dataclasses import dataclass
from itertools import chain

here = Path(__file__).parent

input_puzzle = (here / "input").read_text()
# input_puzzle = (
#     "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,"
#     "1698522-1698528,446443-446449,38593856-38593862,565653-565659,"
#     "824824821-824824827,2121212118-2121212124"
# )


@dataclass
class Range:
    start: int
    end: int

    @classmethod
    def from_string(cls, s: str) -> "Range":
        start, end = map(int, s.split("-"))
        return cls(start, end)

    def contains(self, number: int) -> bool:
        return self.start <= number <= self.end

    def yield_invalid(self, max_repetitions: int | None = 2):
        # Get number of digits
        Ndigit_min = len(str(self.start))
        Ndigit_max = len(str(self.end))

        if max_repetitions is None:
            max_repetitions = Ndigit_max  # worst case: all digits are the same

        yielded_set: set[int] = set()

        for repetitions in range(2, max_repetitions + 1):
            startN = 10 ** ((Ndigit_min + 1) // repetitions - 1)
            endN = 10 ** ((Ndigit_max + 1) // repetitions) - 1

            for i in range(startN, endN + 1):
                full_str = "".join(str(i) for _ in range(repetitions))
                full_num = int(full_str)
                if self.contains(full_num) and full_num not in yielded_set:
                    yielded_set.add(full_num)
                    yield full_num


# Part 1
chunks = [Range.from_string(chunk) for chunk in input_puzzle.split(",")]
Ninvalid = sum(chain.from_iterable(chunk.yield_invalid() for chunk in chunks))
print("Part 1:", Ninvalid)

# Part 2 - allow repetitions to be larger than 2
chunks = [Range.from_string(chunk) for chunk in input_puzzle.split(",")]
Ninvalid = sum(
    chain.from_iterable(chunk.yield_invalid(max_repetitions=None) for chunk in chunks)
)
print("Part 2:", Ninvalid)
