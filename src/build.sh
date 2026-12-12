#!/bin/bash
# Build both skills from one source of truth.
#   core/            shared method, examples, formats, record, agent briefs, engine.py
#   modules/judge/   writing-engine SKILL.md
#   modules/math/    writing-engine-math SKILL.md, math.md, extra agents, measure.py
# Output: dist/writing-engine/ and dist/writing-engine-math/ (each standalone)
set -euo pipefail
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist

core() {  # $1 = target dir
  mkdir -p "$1/agents" "$1/scripts"
  cp core/method.md core/examples.md core/formats.md core/record.md core/taste.md "$1/"
  cp core/agents/*.md "$1/agents/"
  cp core/scripts/engine.py "$1/scripts/"
}

E=dist/writing-engine
core "$E"
cp modules/judge/SKILL.md "$E/SKILL.md"

M=dist/writing-engine-math
core "$M"
cp modules/math/SKILL.md "$M/SKILL.md"
# the math skill runs the full engine procedure as its step 1: ship it as engine.md, minus frontmatter
awk 'BEGIN{f=0} /^---$/{f++; next} f>=2' modules/judge/SKILL.md > "$M/engine.md"
cp modules/math/math.md "$M/"
cp modules/math/agents/*.md "$M/agents/"
cp modules/math/scripts/measure.py "$M/scripts/"

python3 -m py_compile "$E/scripts/engine.py" "$M/scripts/engine.py" "$M/scripts/measure.py"
find dist -name "__pycache__" -prune -exec rm -rf {} +
echo "built:"; find dist -type f | sort
du -sh dist/*
