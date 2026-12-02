import sys
import math
from collections import Counter
from typing import Tuple

sys.path.append('../..')
from aoc_lib.get_input import get_input_file, get_example_file
from aoc_lib.utilities import *
from aoc_lib.extra_input_utils import *
from aoc_lib.directions import *

WAYPOINTS = 'roygbv'
N = len(WAYPOINTS)
POSITIONS = {c: i for i, c in enumerate(WAYPOINTS)}


def parse(data: str) -> list[str]:
	lines = split_data_on_newlines(data)
	return lines


def solve(program: str) -> Tuple[int, int]:
	p1 = p2 = 0
	idx = POSITIONS['r']
	for p in program:
		new_idx = POSITIONS[p]
		p1 += (new_idx - idx) % N or N
		idx = new_idx

	counts = Counter(program)
	print(counts)
	p = 'r'
	while counts:
		ppp = {c: ((POSITIONS[c] - POSITIONS[p]) % N or N) for c in counts.keys()}
		new_p = max(ppp, key=ppp.get)
		p2 += ppp[new_p]
		counts[new_p] -= 1
		if counts[new_p] == 0:
			del counts[new_p]
		p = new_p

	return p1, p2

def aoc(data: str, _, prefix: str) -> None:
	lines = parse(data)
	part1, part2 = solve(lines[0])
	print(f'{prefix} part 1: {part1} and part 2: {part2}')


if __name__ == '__main__':
	program_args = parse_args()
	if 'example' in program_args.mode:
		aoc(get_example_file(), program_args, 'Example')
	if 'solution' in program_args.mode:
		aoc(get_input_file(), program_args, 'Solution')
