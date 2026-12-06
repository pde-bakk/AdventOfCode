import sys
import math
from collections import deque
from typing import Tuple

sys.path.append('../..')
from aoc_lib.get_input import get_input_file, get_example_file
from aoc_lib.utilities import *
from aoc_lib.extra_input_utils import *
from aoc_lib.directions import *


def parse(data: str) -> list[str]:
	lines = split_data_on_newlines(data)
	return lines

def press(button: str, starting_value: int) -> int:
	if '*' in button:
		return starting_value * int(button[1:])
	elif '/' in button:
		return starting_value // int(button[1:])
	elif '->' in button:
		a,b = button.split('->')
		return int(str(starting_value).replace(a, b))
	elif button == 'oct':
		return int(oct(starting_value)[2:])
	elif button == 'bksp':
		return starting_value // 10
	else:
		return 10 * starting_value + int(button)


def solve(lines: list[str]) -> Tuple[int, int]:
	buttons = [s[1:-1] for s in lines[0].split()]
	q = deque([(0, 0)])
	p1 = set()
	p2 = set()
	while q:
		i, node = q.popleft()
		if node in p2:
			continue
		if i <= 3:
			p1.add(node)
		p2.add(node)
		for button in buttons:
			new_node = press(button, node)
			if new_node < 10_000:
				q.append((i + 1, new_node))

	return sum(p1), sum(p2)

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
