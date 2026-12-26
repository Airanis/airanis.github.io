#!/usr/bin/env bash
# install/airanis.sh on a made-up server, with a docker that only notes what it is asked. Usage: tests/airanis-sh.sh
set -uo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"; t="$(mktemp -d)"; trap 'rm -rf "$t"' EXIT
mkdir -p "$t/bin" "$t/home/config" "$t/home/data/gateway" "$t/home/data/store" "$t/home/secrets" "$t/out"
cat >"$t/bin/docker" <<'D'
#!/usr/bin/env bash
echo "$*" >>"$DOCKER_LOG"
[ "$*" = "compose ps --services --status running" ] && printf 'gateway\nstore\n'
exit 0
D
chmod +x "$t/bin/docker"; export PATH="$t/bin:$PATH" DOCKER_LOG="$t/docker.log"
cp "$here/install/airanis.sh" "$here/install/compose.yml" "$t/home/"; cd "$t/home"
echo "a = 1" >config/gateway.toml; echo "KEY=s3cret" >.env; echo "the data" >"data/store/a file.db"; echo k >secrets/k; chmod 600 .env
echo "correct horse" >"$t/pw"; echo "wrong horse" >"$t/bad"
bad=0; ok() { if eval "$2"; then echo "ok    $1"; else echo "WRONG $1"; bad=1; fi; }
run() { ./airanis.sh "$@" >"$t/said" 2>&1; }

ok "a backup" 'run backup "$t/out" --password-file "$t/pw"'
f="$(ls "$t"/out/*.gpg)"
ok "only for its owner, encrypted" '[ "$(stat -c %a "$f")" = 600 ] && ! grep -qa "s3cret\|the data" "$f"'
ok "stopped, then started what ran" 'grep -qx "compose stop" "$DOCKER_LOG" && grep -qx "compose start gateway store" "$DOCKER_LOG"'
ok "its date for the apps" 'python3 -c "import json,time;assert time.time()-json.load(open(\"data/gateway/backup.json\"))[\"at\"]<60"'
ok "checked" 'run check "$f" --password-file "$t/pw"'
ok "refused with another password" '! run check "$f" --password-file "$t/bad" && grep -q "Wrong password" "$t/said"'
head -c -40 "$f" >"$t/cut.gpg"; python3 -c 'import sys;b=bytearray(open(sys.argv[1],"rb").read());b[len(b)//2]^=1;open(sys.argv[2],"wb").write(b)' "$f" "$t/bent.gpg"
ok "refused when cut" '! run restore "$t/cut.gpg" --password-file "$t/pw"'
ok "refused when changed" '! run restore "$t/bent.gpg" --password-file "$t/pw" && [ -f "data/store/a file.db" ] && ! ls -d before-* .restore-* 2>/dev/null'
echo "newer" >"data/store/a file.db"; rm config/gateway.toml; >"$DOCKER_LOG"
ok "restored" 'run restore "$f" --password-file "$t/pw" && [ "$(cat "data/store/a file.db")" = "the data" ] && [ -f config/gateway.toml ] && [ "$(stat -c %a .env)" = 600 ]'
ok "what was there kept aside" '[ "$(cat before-restore-*/data/store/"a file.db")" = newer ] && ! ls -d .restore-* airanis-backup 2>/dev/null && grep -qx "compose up -d" "$DOCKER_LOG"'
mkdir "$t/new"; cp airanis.sh "$t/new"
ok "on an empty machine" '"$t/new/airanis.sh" restore "$f" --password-file "$t/pw" >/dev/null 2>&1 && [ "$(cat "$t/new/.env")" = "KEY=s3cret" ] && ! ls -d "$t"/new/before-* 2>/dev/null'
touch "$t/out/airanis-server-2020-01-0"{1,2}"-000000.tar.gz.gpg" "$t/out/mine.gpg"
ok "the last ones kept, nothing else touched" 'sleep 1; run backup "$t/out" --keep 2 --password-file "$t/pw" && [ "$(ls "$t"/out/airanis-server-* | wc -l)" = 2 ] && [ -f "$t/out/mine.gpg" ] && [ -f "$f" ]'
>"$DOCKER_LOG"; chmod 000 "data/store/a file.db"
[ "$(id -u)" = 0 ] || ok "a file it cannot read: no backup, the services run again" '! run backup "$t/out" --password-file "$t/pw" && grep -qx "compose start gateway store" "$DOCKER_LOG" && [ "$(ls "$t"/out/airanis-server-* | wc -l)" = 2 ] && ! ls "$t"/out/*.part 2>/dev/null'
ok "not into the data" '! run backup data/x --password-file "$t/pw"'
exit $bad
