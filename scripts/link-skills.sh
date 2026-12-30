#!/usr/bin/env bash
set -euo pipefail

# Adapted from mattpocock/skills; see README.md and LICENSE at the repository root.

usage() {
  cat <<'HELP'
Usage: link-skills.sh [install|remove] [--global | --project DIR] [--all | NAME ...]

  install, add      Link skills from this checkout (default).
  remove, uninstall Remove only matching symlinks to this checkout.
  -g, --global      Use ~/.agents/skills (default).
  -p, --project DIR Use DIR/.agents/skills. Use . for the current directory.
  --all             Select all skills (default when no names are given).
  -h, --help        Show this help.

Examples:
  link-skills.sh install --global explain unslop
  link-skills.sh install --project . --all
  link-skills.sh remove --project ../my-app explain unslop
HELP
}

fail() {
  echo "error: $*" >&2
  exit 1
}

action=install
case "${1:-}" in
  install|add) shift ;;
  remove|uninstall) action=remove; shift ;;
esac

root=
all=false
while (( $# )); do
  case "$1" in
    -g|--global)
      [[ -z "$root" ]] || fail "choose only one destination"
      root="${HOME:?}"
      ;;
    -p|--project)
      [[ -z "$root" ]] || fail "choose only one destination"
      [[ -n "${2:-}" ]] || fail "--project requires a directory (use . for the current directory)"
      root="$2"
      shift
      ;;
    --all) all=true ;;
    -h|--help) usage; exit 0 ;;
    -*) fail "unknown option: $1 (see --help)" ;;
    *) break ;;
  esac
  shift
done
[[ "$all" == false || $# == 0 ]] || fail "choose --all or individual skill names"

unset CDPATH
repo="$(cd -P -- "$(dirname "$0")/.." && pwd)"
root="${root:-${HOME:?}}"
[[ -d "$root" ]] || fail "directory not found: $root"
root="$(cd -P -- "$root" && pwd)"
dest="$root/.agents/skills"

sources=()
while IFS= read -r -d '' skill_md; do
  sources+=("${skill_md%/SKILL.md}")
done < <(find "$repo/skills" -type d \( -name node_modules -o -name deprecated -o -name misc \) -prune \
  -o -type f -name SKILL.md -print0)

(( ${#sources[@]} )) || fail "no skills found in $repo/skills"
if (( $# )); then
  selected=()
  for name in "$@"; do
    match=
    for src in "${sources[@]}"; do
      [[ "${src##*/}" == "$name" ]] || continue
      [[ -z "$match" ]] || fail "ambiguous skill name: $name"
      match="$src"
    done
    [[ -n "$match" ]] || fail "unknown skill: $name"
    selected+=("$match")
  done
  sources=("${selected[@]}")
fi

for dir in "$root/.agents" "$dest"; do
  if [[ -L "$dir" ]]; then
    resolved="$(cd -P -- "$dir" && pwd)"
    case "$resolved" in
      "$repo"|"$repo"/*) fail "$dir is a symlink into this repo ($resolved)" ;;
    esac
  fi
done

if [[ "$action" == install ]]; then
  mkdir -p "$dest"
fi

status=0
for src in "${sources[@]}"; do
  name="${src##*/}"
  target="$dest/$name"
  if [[ -L "$target" && "$target" -ef "$src" ]]; then
    if [[ "$action" == install ]]; then
      echo "already linked $name -> $src ($dest)"
    elif unlink "$target"; then
      echo "removed $target"
    else
      status=1
    fi
  elif [[ -e "$target" || -L "$target" ]]; then
    echo "error: $target already exists and is not a link to $src" >&2
    status=1
  elif [[ "$action" == install ]]; then
    if ln -s "$src" "$dest/"; then
      echo "linked $name -> $src ($dest)"
    else
      status=1
    fi
  fi
done

exit "$status"
