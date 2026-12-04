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


def shortest_repeating_pattern(barcode: str):
	for p in range(1, len(barcode) + 1):
		pattern = p * ['?']
		ok = True
		for i, c in enumerate(barcode):
			if c == '?':
				continue
			r = i % p
			if pattern[r] == '?':
				pattern[r] = c
			elif pattern[r] != c:
				ok = False
				break
		if ok:
			return ''.join(pattern)
	return barcode


def solve(lines: list[str]) -> Tuple[int, int]:
	p1 = p2 = 0
	for line in lines:
		p1 += len(shortest_repeating_pattern(line))
	p2 = len(shortest_repeating_pattern(''.join(lines)))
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
