#!/bin/sh
# Install this kit's skills, tools and rules for Claude Code. Safe to run again.
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/.claude/skills ~/tools
cp -r "$HERE"/skills/* ~/.claude/skills/
cp "$HERE"/tools/*.py "$HERE"/tools/*.sh ~/tools/ && chmod +x ~/tools/*.sh
# The user asked for the Emil Kowalski skills (installed by pc-setup.sh / the cloud setup) to be usable without typing
# their slash command: drop their manual-only flag. Only emil-* is touched; other skills keep their own setting.
for f in ~/.claude/skills/emil-*/SKILL.md; do [ -f "$f" ] && sed -i '/^disable-model-invocation: *true *$/d' "$f"; done
# The user's standing rules: kept as one marked block in ~/.claude/CLAUDE.md (replaced, never duplicated).
C=~/.claude/CLAUDE.md; touch "$C"
sed -i '/<!-- claude-media-kit rules -->/,/<!-- \/claude-media-kit rules -->/d' "$C"
cat "$HERE/CLAUDE-rules.md" >> "$C"
echo "claude-media-kit: skills $(ls "$HERE"/skills | tr '\n' ' ')installed; tools in ~/tools; rules in $C"
