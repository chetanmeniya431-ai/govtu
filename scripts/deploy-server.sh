#!/bin/bash
# =============================================================
# GSSSB Prelim Tutor → https://govtu.nirmantra.com
# One script that does everything on the Nirmantra server:
#   code, .env (random secrets), build, start, nginx site, checks.
#
# Run as root on the server:
#   curl -fsSL https://raw.githubusercontent.com/chetanmeniya431-ai/govtu/main/scripts/deploy-server.sh | bash
# or, if the repo is already cloned:
#   bash /srv/govtu/scripts/deploy-server.sh
#
# Safe to run again: it updates the code, keeps the existing .env and
# nginx file, and rebuilds. Later deploys are done by Jenkins (Jenkinsfile).
#
# Before the first run: add the DNS record for govtu.nirmantra.com
# (same type/target as the other *.nirmantra.com demos, e.g. Cloudflare A record, proxied).
# =============================================================
set -euo pipefail

DOMAIN="govtu.nirmantra.com"
PORT="8014"
REPO_SSH="git@github.com:chetanmeniya431-ai/govtu.git"
REPO_HTTPS="https://github.com/chetanmeniya431-ai/govtu.git"
DIR="${GOVTU_DIR:-/srv/govtu}"

say()  { echo -e "\n==> $*"; }
warn() { echo "    WARNING: $*"; }
die()  { echo "    ERROR: $*" >&2; exit 1; }

main() {
[ "$(id -u)" = "0" ] || die "run as root"
command -v docker >/dev/null || die "docker is not installed"
docker compose version >/dev/null 2>&1 || die "docker compose plugin is missing"
command -v nginx >/dev/null || die "nginx is not installed"

# -------------------------------------------------------------
say "1/7 Pre-flight checks"
if ss -ltn | grep -q ":$PORT "; then
    owner=$(docker ps --format '{{.Names}} {{.Ports}}' | grep ":$PORT->" | awk '{print $1}' || true)
    case "$owner" in govtu-*) echo "    port $PORT is ours ($owner)";; *) die "port $PORT is already used by: ${owner:-a host process}";; esac
fi
free -h | sed -n 1,3p
resolved=$(getent hosts "$DOMAIN" | awk '{print $1}' | head -1 || true)
[ -n "$resolved" ] && echo "    DNS: $DOMAIN → $resolved" || warn "DNS for $DOMAIN not found yet. Add the record; the site will work once it resolves."

# -------------------------------------------------------------
say "2/7 Get the code into $DIR"
if [ -d "$DIR/.git" ]; then
    git -C "$DIR" fetch --quiet origin main
    git -C "$DIR" reset --quiet --hard origin/main
else
    mkdir -p "$(dirname "$DIR")"
    git clone --quiet "$REPO_SSH" "$DIR" 2>/dev/null \
        || git clone --quiet "$REPO_HTTPS" "$DIR" \
        || die "cannot clone the repo (is it private? add the server key /root/.ssh/id_github to GitHub)"
fi
echo "    $(git -C "$DIR" log --oneline -1)"
chmod +x "$DIR/docker/entrypoint.sh"

# -------------------------------------------------------------
say "3/7 Server .env (created once, secrets kept on later runs)"
ENV="$DIR/.env"
set_env() {  # key value — replace or append
    if grep -q "^$1=" "$ENV"; then sed -i "s#^$1=.*#$1=$2#" "$ENV"; else echo "$1=$2" >> "$ENV"; fi
}
if [ ! -f "$ENV" ]; then
    cp "$DIR/.env.example" "$ENV"
    set_env DB_PASSWORD "$(openssl rand -hex 16)"
    set_env DB_ROOT_PASSWORD "$(openssl rand -hex 16)"
    echo "    created $ENV with random database passwords"
else
    echo "    $ENV exists, secrets kept"
fi
# Production keys: always enforced, so the app never runs in debug or on a public port.
for kv in "APP_ENV=production" "APP_DEBUG=false" "APP_URL=https://$DOMAIN" "APP_BIND=127.0.0.1" \
          "APP_PORT=$PORT" "LOG_LEVEL=warning" "COMPOSE_FILE=docker-compose.yml:docker-compose.prod.yml"; do
    set_env "${kv%%=*}" "${kv#*=}"
done
chmod 600 "$ENV"

# -------------------------------------------------------------
say "4/7 Build and start (Jenkins paused during the build to save RAM)"
swapon --show | grep -q . || { [ -f /swapfile ] && swapon /swapfile && echo "    swap turned on"; } || warn "no swap"
if docker ps --format '{{.Names}}' | grep -qx jenkins; then
    docker stop jenkins >/dev/null && echo "    Jenkins paused"
    trap 'docker start jenkins >/dev/null 2>&1 && echo "    Jenkins started again"' EXIT
fi
cd "$DIR"
docker compose build app < /dev/null 2>&1 | tail -3 || { warn "build failed, retrying in 20 s"; sleep 20; docker compose build app < /dev/null 2>&1 | tail -3; }
docker compose up -d < /dev/null 2>&1 | tail -3

echo "    waiting for the app (migrate + content import + asset build, about 1-2 minutes)..."
ok=""
for i in $(seq 1 60); do
    code=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$PORT/up" || true)
    [ "$code" = "200" ] && { ok=1; break; }
    sleep 5
done
[ -n "$ok" ] || { docker compose logs --tail 40 app < /dev/null; die "app did not become healthy on 127.0.0.1:$PORT"; }
echo "    app healthy on 127.0.0.1:$PORT"
docker compose exec -T app php artisan tutor:import < /dev/null

# -------------------------------------------------------------
say "5/7 Nginx site for $DOMAIN"
SITE="/etc/nginx/sites-available/$DOMAIN"
if [ -f "$SITE" ]; then
    echo "    $SITE exists, kept"
else
    # Copy an existing *.nirmantra.com site so HTTPS / Cloudflare settings match the other demos.
    TEMPLATE=$(grep -rlE "server_name[^;]*\b(restaurant|rag|trade|property)\.nirmantra\.com" /etc/nginx/sites-enabled/ 2>/dev/null | head -1 || true)
    if [ -n "$TEMPLATE" ]; then
        sed -E -e "s#server_name [^;]+;#server_name $DOMAIN;#g" \
               -e "s#(proxy_pass https?://(127\.0\.0\.1|localhost)):[0-9]+#\1:$PORT#g" \
               -e "s#/etc/letsencrypt/live/[^/]+/#/etc/letsencrypt/live/$DOMAIN/#g" \
               "$TEMPLATE" > "$SITE"
        echo "    wrote $SITE (copied from $(basename "$TEMPLATE"))"
        if grep -q "/etc/letsencrypt/live/$DOMAIN/" "$SITE" && [ ! -d "/etc/letsencrypt/live/$DOMAIN" ]; then
            # Template uses a Let's Encrypt certificate: start with plain HTTP, certbot adds HTTPS below.
            warn "template uses Let's Encrypt; writing a plain HTTP site first"
            TEMPLATE=""
        fi
    fi
    if [ -z "$TEMPLATE" ]; then
        cat > "$SITE" <<EOF
server {
    listen 80;
    server_name $DOMAIN;
    client_max_body_size 20M;

    location / {
        proxy_pass http://127.0.0.1:$PORT;
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
        proxy_read_timeout 120;
    }
}
EOF
        echo "    wrote $SITE (plain template)"
    fi
fi
ln -sf "$SITE" "/etc/nginx/sites-enabled/$DOMAIN"
nginx -t && systemctl reload nginx

# -------------------------------------------------------------
say "6/7 HTTPS"
if grep -q "listen 443" "$SITE"; then
    echo "    site already has HTTPS"
elif command -v certbot >/dev/null && [ -n "$resolved" ]; then
    # Only when the server serves HTTPS itself (no Cloudflare proxy in front). Skipped if it fails.
    certbot --nginx -d "$DOMAIN" --non-interactive --agree-tos --redirect --register-unsafely-without-email \
        && echo "    certificate installed" \
        || warn "certbot failed; if Cloudflare proxies this domain, its SSL covers HTTPS and this is fine"
else
    echo "    no certbot or no DNS yet: HTTPS is expected from Cloudflare (proxied record)"
fi

# -------------------------------------------------------------
say "7/7 Checks"
for u in "http://127.0.0.1:$PORT/up" "https://$DOMAIN/up" "https://$DOMAIN/" "https://$DOMAIN/maths" "https://$DOMAIN/mock"; do
    printf "    %-45s %s\n" "$u" "$(curl -s -m 20 -o /dev/null -w '%{http_code}' "$u" || echo ERR)"
done
echo
echo "    Done. Site: https://$DOMAIN"
echo "    Next deploys: push to main → Jenkins job 'govtu' (Jenkinsfile) with DEPLOY_PATH=$DIR"
}

main "$@"
