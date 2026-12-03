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


def solve(lines: list[str]) -> Tuple[int, int]:
	p1 = p2 = 0
	for y1, line in enumerate(lines):
		for x1, c in enumerate(line):
			if c == '#':
				for x2, c2 in enumerate(line[x1+1:], start=x1+1):
					y2 = y1 + (x2 - x1)
					if y2 < len(lines) and c2 == '#' and lines[y2][x1] == '#' and lines[y2][x2] == '#':
						p1 += 1

	for y, line in enumerate(lines):
		for x, c in enumerate(line):
			if c == '#':
				# print(f'Checking {y,x = }')
				for ny in range(y, len(lines)):
					for nx in range(x + 1, len(lines[ny])):
						if lines[ny][nx] == '#':
							dy = ny - y
							dx = nx - x
							A = y, x
							B = ny, nx
							C = ny + dx, nx - dy
							D = y + dx, x - dy
							if all([0 <= yy < len(lines) and 0 <= xx < len(lines[0]) and lines[yy][xx] == '#' for yy,xx in (A, B, C, D)]):
								p2 += 1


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
