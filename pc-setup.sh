#!/bin/sh
# Set up this kit on your own computer (Windows: run in Git Bash; Mac/Linux: Terminal). Safe to run again.
# Installs: this kit's skills and rules, taste-skill (anti-generic web design), Emil Kowalski's animation skills.
set -u
T=$(mktemp -d); mkdir -p ~/.claude/skills
K=~/claude-media-kit
if [ -d "$K/.git" ]; then git -C "$K" pull -q || true; else git clone -q --depth 1 https://github.com/takushige/claude-media-kit.git "$K"; fi
sh "$K/install.sh"
git clone -q --depth 1 https://github.com/Leonxlnx/taste-skill.git "$T/taste" && cp -r "$T/taste/skills/taste-skill" ~/.claude/skills/ && echo "taste-skill installed"
git clone -q --depth 1 https://github.com/emilkowalski/skill.git "$T/emil" && for s in "$T"/emil/skills/*/; do
  rm -rf ~/.claude/skills/emil-"$(basename "$s")"; cp -r "$s" ~/.claude/skills/emil-"$(basename "$s")"; done && echo "emil animation skills installed"
rm -rf "$T"
if command -v claude >/dev/null 2>&1; then
  claude plugin marketplace add anthropics/claude-plugins-official >/dev/null 2>&1 || true
  claude plugin install frontend-design@claude-plugins-official -y >/dev/null 2>&1 && echo "frontend-design plugin installed" || true
fi
echo "Done. Start a NEW Claude tab so the skills load."
