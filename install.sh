#!/bin/sh
# Install this kit's skills, tools and rules for Claude Code. Safe to run again.
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/.claude/skills ~/tools
cp -r "$HERE"/skills/* ~/.claude/skills/
cp "$HERE"/tools/*.py "$HERE"/tools/*.sh ~/tools/ && chmod +x ~/tools/*.sh
# The user wants every installed skill usable without typing its slash command: drop the manual-only flag.
for f in ~/.claude/skills/*/SKILL.md; do [ -f "$f" ] && sed -i '/^disable-model-invocation: *true *$/d' "$f"; done
# The user's standing rules: kept as one marked block in ~/.claude/CLAUDE.md (replaced, never duplicated).
C=~/.claude/CLAUDE.md; touch "$C"
sed -i '/<!-- claude-media-kit rules -->/,/<!-- \/claude-media-kit rules -->/d' "$C"
cat "$HERE/CLAUDE-rules.md" >> "$C"
echo "claude-media-kit: skills $(ls "$HERE"/skills | tr '\n' ' ')installed; tools in ~/tools; rules in $C"
