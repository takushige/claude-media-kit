#!/bin/sh
# Install this kit's skills and tools for Claude Code. Safe to run again.
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/.claude/skills ~/tools
cp -r "$HERE"/skills/* ~/.claude/skills/
cp "$HERE"/tools/*.py "$HERE"/tools/*.sh ~/tools/ && chmod +x ~/tools/*.sh
echo "claude-media-kit: skills $(ls "$HERE"/skills | tr '\n' ' ')installed; tools in ~/tools"
