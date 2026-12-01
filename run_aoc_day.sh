#!/bin/bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

year=$(date +%Y)
day=$(date +%d)

# Optional year/day positional args, then optional --, then script args
if [[ $# -ge 1 && "$1" =~ ^[0-9]{4}$ ]]; then
  year="$1"
  shift
fi
if [[ $# -ge 1 && "$1" =~ ^[0-9]{1,2}$ ]]; then
  day="$1"
  shift
fi
if [[ $# -ge 1 && "$1" == "--" ]]; then
  shift
fi

day_padded=$(printf '%02d' "$((10#$day))")
target_dir="${repo_root}/${year}/day${day_padded}"
script_name="day${day_padded}.py"
script_path="${target_dir}/${script_name}"

if [[ ! -f "$script_path" ]]; then
  echo "No script at ${script_path} — run ./start_aoc_day.sh first?" >&2
  exit 1
fi

cd "$target_dir"
exec uv run --project "$repo_root" python "${script_name}" "$@"
