#!/bin/sh
# Set up this kit on your own computer (Windows: run in Git Bash; Mac/Linux: Terminal). Safe to run again.
# Installs: this kit's skills and rules, taste-skill (anti-generic web design), Emil Kowalski's animation skills.
set -u
T=$(mktemp -d); mkdir -p ~/.claude/skills
K=~/claude-media-kit
if [ -d "$K/.git" ]; then git -C "$K" pull -q || true; else git clone -q --depth 1 https://github.com/takushige/claude-media-kit.git "$K"; fi
sh "$K/install.sh"
# Third-party skills are pinned to the commits that were reviewed; update the SHAs on purpose, never automatically.
get() { mkdir -p "$2" && git -C "$2" init -q && git -C "$2" fetch -q --depth 1 "$1" "$3" && git -C "$2" checkout -q FETCH_HEAD \
  && [ "$(git -C "$2" rev-parse HEAD)" = "$3" ]; }
get https://github.com/Leonxlnx/taste-skill.git "$T/taste" 952435f63acece7d2fcb4b4d3c1786c1c43603e0 && cp -r "$T/taste/skills/taste-skill" ~/.claude/skills/ && echo "taste-skill installed"
get https://github.com/emilkowalski/skill.git "$T/emil" f2a50de0df80919bea4a498af1c7d2b38bce5ebf && for s in "$T"/emil/skills/*/; do
  rm -rf ~/.claude/skills/emil-"$(basename "$s")"; cp -r "$s" ~/.claude/skills/emil-"$(basename "$s")"; done && echo "emil animation skills installed"
rm -rf "$T"
if command -v claude >/dev/null 2>&1; then
  claude plugin marketplace add anthropics/claude-plugins-official >/dev/null 2>&1 || true
  claude plugin install frontend-design@claude-plugins-official -y >/dev/null 2>&1 && echo "frontend-design plugin installed" || true
fi
echo "Done. Start a NEW Claude tab so the skills load."
