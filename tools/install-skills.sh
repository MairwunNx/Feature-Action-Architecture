#!/bin/sh
# Installs the agent skills of Feature-Action Architecture into a project.
#
#   curl -fsSL https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/tools/install-skills.sh | sh
#   curl -fsSL https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/tools/install-skills.sh | sh -s -- --agents
#
# The script downloads master of MairwunNx/Feature-Action-Architecture and copies the five skills
# of plugins/faa/skills/ into .claude/skills/ of the current directory. Run it from the project root.
set -eu

REPO="MairwunNx/Feature-Action-Architecture"
SKILLS="faa faa-setup faa-new faa-migrate faa-review"
dest=".claude/skills"
ref="master"

usage() {
    cat <<'EOF'
Usage: install-skills.sh [--agents | --dir PATH] [--global] [--ref REF]

  (no flag)   .claude/skills/ of the project: Claude Code without the plugin
  --agents    .agents/skills/ of the project: OpenCode, Codex, Gemini CLI, Cursor, Cursor CLI
  --dir PATH  any other skills folder
  --global    the folder in your home directory instead of the project: ~/.claude/skills/ or ~/.agents/skills/
  --ref REF   a branch, a tag, or a commit instead of master

Keep the skills in one folder only: OpenCode and Cursor read both .claude/skills/ and .agents/skills/,
and a skill in both makes OpenCode warn and Cursor may load it twice.
EOF
}

global=false
while [ $# -gt 0 ]; do
    case "$1" in
        --agents) dest=".agents/skills" ;;
        --dir) [ $# -ge 2 ] || { usage >&2; exit 2; }; dest="$2"; shift ;;
        --global) global=true ;;
        --ref) [ $# -ge 2 ] || { usage >&2; exit 2; }; ref="$2"; shift ;;
        -h|--help) usage; exit 0 ;;
        *) echo "install-skills: unknown option $1" >&2; usage >&2; exit 2 ;;
    esac
    shift
done

if $global; then
    case "$dest" in
        .claude/skills|.agents/skills) dest="$HOME/$dest" ;;
        *) echo "install-skills: --global works with the default folder or --agents" >&2; exit 2 ;;
    esac
fi

for tool in curl tar; do
    command -v "$tool" >/dev/null 2>&1 || { echo "install-skills: $tool is missing" >&2; exit 1; }
done

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

url="https://codeload.github.com/$REPO/tar.gz/$ref"
echo "Downloading $url"
curl -fsSL "$url" | tar -xz -C "$tmp"
src=$(find "$tmp" -mindepth 1 -maxdepth 1 -type d | head -n 1)/plugins/faa/skills

for skill in $SKILLS; do
    [ -f "$src/$skill/SKILL.md" ] || { echo "install-skills: $ref has no $skill skill" >&2; exit 1; }
done

mkdir -p "$dest"
for skill in $SKILLS; do
    rm -rf "${dest:?}/$skill"
    cp -R "$src/$skill" "$dest/$skill"
done
echo "Installed $SKILLS into $dest"

case "$dest" in
    *.claude/skills) other=$(echo "$dest" | sed 's/\.claude\/skills$/.agents\/skills/') ;;
    *.agents/skills) other=$(echo "$dest" | sed 's/\.agents\/skills$/.claude\/skills/') ;;
    *) other="" ;;
esac
if [ -n "$other" ] && [ -f "$other/faa/SKILL.md" ]; then
    echo "Warning: $other holds the FAA skills too. OpenCode warns about each name and Cursor may load each skill twice: remove one copy." >&2
fi
