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
	def handle_button_presses(bs: list[str]):
		result = 0
		for button in bs:
			if '*' in button:
				new_value = result * int(button[1:])
				if new_value < 10_000:
					result = new_value
			elif '/' in button:
				result //= int(button[1:])
			elif '->' in button:
				a,b = button.split('->')
				result = int(str(result).replace(a, b))
			elif button == 'oct':
				new_value = int(oct(result)[2:])
				if new_value < 10_000:
					result = new_value
			elif button == 'bksp':
				result //= 10
			else:
				new_value = 10 * result + int(button)
				if new_value < 10_000:
					result = new_value
		return result
	def count(combs: list[str]):
		seen = set()
		for comb in combs:
			# print(f'comb: {comb}')
			outcome = handle_button_presses(comb)
			# if outcome not in seen:
			# 	print(f'{comb} -> {outcome}')
			seen.add(outcome)
		return sum(seen)
	buttons = [s[1:-1] for s in lines[0].split()]
	p1 = count(combos_up_to(buttons, max_len=3, min_len=1))
	p2 = count(combos_up_to(buttons, max_len=10, min_len=1))
	return p1, p2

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
