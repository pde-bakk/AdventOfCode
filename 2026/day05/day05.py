import itertools
import sys
import math
from typing import Tuple

sys.path.append('../..')
from aoc_lib.get_input import get_input_file, get_example_file
from aoc_lib.utilities import *
from aoc_lib.extra_input_utils import *
from aoc_lib.directions import *


def parse(data: str) -> list[str]:
	lines = split_data_on_newlines(data)
	return lines


def combos_up_to(iterable, max_len, min_len=1):
	pool = tuple(iterable)
	return itertools.chain.from_iterable(
		itertools.product(pool, repeat=r)
		for r in range(min_len, max_len + 1)
	)

def solve(lines: list[str]) -> Tuple[int, int]:
	p2 = 0
	def press(button: str, result: int) -> int:
		if '*' in button:
			return result * int(button[1:])
		elif '/' in button:
			return result // int(button[1:])
		elif '->' in button:
			a,b = button.split('->')
			return int(str(result).replace(a, b))
		elif button == 'oct':
			return int(oct(result)[2:])
		elif button == 'bksp':
			return result // 10
		else:
			return 10 * result + int(button)
	def count(combs: list[str]):
		seen = set()
		for comb in combs:
			result = 0
			for b in comb:
				result = press(b, result)
			seen.add(result)
		return sum(seen)
	buttons = [s[1:-1] for s in lines[0].split()]
	p1 = count(combos_up_to(buttons, max_len=3, min_len=1))
	todo, seen = {0}, {0}
	for _ in range(1000):
		todo = {n for d in todo for b in buttons if (n :=press(b, d)) <= 10000} - seen
	# p2 = count(combos_up_to(buttons, max_len=10, min_len=1))
	return p1, sum(todo)

def aoc(data: str, _, prefix: str) -> None:
	lines = parse(data)
	part1, part2 = solve(lines)
	print(f'{prefix} part 1: {part1} and part 2: {part2}')


if __name__ == '__main__':
	program_args = parse_args()
	if 'example' in program_args.mode:
		aoc(get_example_file(), program_args, 'Example')
	if 'solution' in program_args.mode:
		aoc(get_input_file(), program_args, 'Solution')
