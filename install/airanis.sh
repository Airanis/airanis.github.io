#!/usr/bin/env bash
# Care of an Airanis server: back up everything, check a backup, restore it. To run from the folder of compose.yml.
# Guide: https://airanis.org/install-server.html#care
#
#   sudo ./airanis.sh backup [folder]        one encrypted file (default folder: ./backups); the services stop meanwhile
#   sudo ./airanis.sh check file             can this backup be opened, is it whole? Changes nothing
#   sudo ./airanis.sh restore file           puts it back; what was there is kept aside, never deleted
#
#   --password-file file      instead of asking for the password (for a scheduled backup; readable by root only)
#   --keep n                  after a good backup, keeps the n last ones of that folder and deletes the older ones
#
# In it: config, data, secrets, web, .env, the compose files. Not in it: the images and Ollama's models, downloaded again.
# The file is encrypted by gpg (AES-256): without the password, nobody opens it. Keep both elsewhere than on this machine.
set -euo pipefail
umask 077
cd "$(dirname "$(readlink -f "$0")")"

say() { printf '%s\n' "$*"; }
die() { printf '%s\n' "$*" >&2; exit 1; }
usage() { sed -n '2,14s/^# \{0,1\}//p' "$0"; exit "${1:-0}"; }

command="${1:-}"; [ $# -gt 0 ] && shift
target="" password_file="" keep=0
while [ $# -gt 0 ]; do case "$1" in
  --password-file) password_file="${2:?--password-file: which file?}"; shift 2 ;;
  --keep) keep="${2:?--keep: how many?}"; [[ "$keep" =~ ^[1-9][0-9]*$ ]] || die "--keep: a number, 1 or more"; shift 2 ;;
  -*) usage 1 >&2 ;;
  *) [ -z "$target" ] || usage 1 >&2; target="$1"; shift ;;
esac; done
case "$command" in backup|check|restore) ;; ""|help|-h|--help) usage ;; *) usage 1 >&2 ;; esac
for tool in gpg tar gzip docker; do command -v "$tool" >/dev/null || die "Missing on this machine: $tool"; done

work="$(mktemp -d)"
stopped=()
finish() {
  code=$?
  trap - EXIT
  # Whatever happened, what was running runs again.
  if [ "${#stopped[@]}" -gt 0 ]; then docker compose start "${stopped[@]}" || say "The services did not start again: docker compose up -d" >&2; fi
  [ -z "${partial:-}" ] || rm -f -- "$partial"
  rm -rf -- "$work"
  exit "$code"
}
trap finish EXIT
trap 'exit 130' INT TERM

password() {                         # into $secret; twice for a new one
  if [ -n "$password_file" ]; then IFS= read -r secret <"$password_file" || [ -n "${secret:-}" ] || die "Empty password file"
  else
    read -rsp "Password of the backup: " secret; echo >&2
    if [ "${1:-}" = new ]; then read -rsp "The same again: " again; echo >&2; [ "$secret" = "$again" ] || die "The two passwords differ."; fi
  fi
  [ "${#secret}" -ge 8 ] || die "The password needs at least 8 characters."
}
# The password goes through a pipe: never in the arguments, which every user of the machine can read.
seal() { gpg --homedir "$work" --batch --yes --quiet --no-tty --pinentry-mode loopback --passphrase-fd 3 --symmetric --cipher-algo AES256 \
             --s2k-digest-algo SHA512 --s2k-count 65011712 --compress-algo none --output "$1" 3< <(printf '%s\n' "$secret"); }
unseal() { gpg --homedir "$work" --batch --quiet --no-tty --pinentry-mode loopback --passphrase-fd 3 --decrypt "$1" 3< <(printf '%s\n' "$secret") 2>"$work/gpg.log"; }
stop() {
  mapfile -t running < <(docker compose ps --services --status running)
  [ "${#running[@]}" -eq 0 ] || { say "Stopping the services…"; stopped=("${running[@]}"); docker compose stop; }
}
start() { [ "${#stopped[@]}" -eq 0 ] || { docker compose start "${stopped[@]}"; stopped=(); say "The services run again."; }; }

whole() {                            # is this backup whole? its list of files goes to $work/list
  unseal "$1" | tar -tzf - >"$work/list" 2>"$work/tar.log" || return 1
  grep -qx 'config/' "$work/list" && grep -qx 'airanis-backup' "$work/list"
}

case "$command" in
backup)
  [ -d config ] && [ -d data ] || die "No Airanis here: airanis.sh belongs beside compose.yml, with config and data."
  folder="${target:-backups}"; mkdir -p "$folder"; folder="$(readlink -f "$folder")"
  for inside in config data secrets web; do case "$folder/" in "$PWD/$inside/"*) die "Not inside $inside: choose another folder." ;; esac; done
  what=(); for f in config data secrets web .env compose*.yml airanis.sh; do [ -e "$f" ] && what+=("$f"); done
  need="$(du -sck -- "${what[@]}" 2>/dev/null | tail -1 | cut -f1)"; free="$(df -Pk "$folder" | awk 'NR==2{print $4}')"
  [ "$free" -gt "$((need + 100000))" ] || die "Not enough room in $folder: $((need / 1024)) MB needed, $((free / 1024)) MB free."
  password new
  file="$folder/airanis-server-$(date +%Y-%m-%d-%H%M%S).tar.gz.gpg"; partial="$file.part"
  date -u +%FT%TZ >"$work/airanis-backup"
  stop
  say "Copying…"
  tar -czf - -C "$work" airanis-backup -C "$PWD" -- "${what[@]}" | seal "$partial" || die "The backup failed (are you root?). Nothing was kept."
  start
  say "Checking…"
  whole "$partial" || die "The backup cannot be read again: nothing was kept."
  mv -- "$partial" "$file"; partial=""
  # For the administrator's page in the apps (Settings, This server).
  if [ -d data/gateway ]; then
    printf '{"at": %s, "bytes": %s}\n' "$(date +%s)" "$(stat -c %s "$file")" >data/gateway/backup.json
    chmod 644 data/gateway/backup.json; [ "$(id -u)" -ne 0 ] || chown --reference=data/gateway data/gateway/backup.json
  fi
  say "Backup made and checked: $file ($(du -h "$file" | cut -f1))"
  if [ "$keep" -gt 0 ]; then
    mapfile -t old < <(find "$folder" -maxdepth 1 -type f -name 'airanis-server-20??-??-??-??????.tar.gz.gpg' | sort -r | tail -n "+$((keep + 1))")
    [ "${#old[@]}" -eq 0 ] || { rm -f -- "${old[@]}"; say "Older ones deleted: ${#old[@]}"; }
  fi
  ;;
check|restore)
  [ -f "$target" ] || die "Which backup? $0 $command file"
  target="$(readlink -f "$target")"
  password
  say "Checking…"
  whole "$target" || die "Wrong password, or the file is damaged. Nothing was changed."
  say "This backup is whole: $(wc -l <"$work/list") files."
  [ "$command" = restore ] || exit 0
  if [ -z "$password_file" ]; then
    read -rp "Replace this server's settings and data by it? What is here now is kept aside. [yes/no] " answer
    [ "$answer" = yes ] || die "Nothing was changed."
  fi
  new="$(mktemp -d "$PWD/.restore-XXXXXX")"
  unseal "$target" | tar -xzpf - --numeric-owner -C "$new" || { rm -rf -- "$new"; die "Could not be unpacked (room? root?). Nothing was changed."; }
  stop
  aside="before-restore-$(date +%Y-%m-%d-%H%M%S)"; mkdir "$aside"
  for f in config data secrets web .env compose*.yml; do [ ! -e "$f" ] || mv -- "$f" "$aside/"; done
  for f in "$new"/* "$new"/.env; do case "${f##*/}" in airanis.sh|airanis-backup) ;; *) [ ! -e "$f" ] || mv -- "$f" . ;; esac; done
  rm -rf -- "$new"; stopped=()
  rmdir "$aside" 2>/dev/null || say "What was here before is in $aside: delete it once all is well."
  docker compose up -d
  say "Restored."
  ;;
esac
