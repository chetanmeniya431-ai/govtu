#!/bin/bash
# Rebuild and restart the site with the code already in this folder, then check it.
# Called by the Jenkins job (see Jenkinsfile) after it pulls the code.
# Unlike deploy-server.sh it does not pause Jenkins, so it is safe to run from a Jenkins job.
set -euo pipefail
cd "$(dirname "$0")/.."

[ -f .env ] || { echo "ERROR: no .env here. Run scripts/deploy-server.sh once first." >&2; exit 1; }
echo "==> Deploying $(git log --oneline -1)"
chmod +x docker/entrypoint.sh
docker compose up -d --build < /dev/null
# nginx keeps the old address of the app container; a restart makes it look it up again.
docker compose restart webserver < /dev/null

echo "==> Waiting for the app (migrate, import, asset build: 1-2 minutes)"
port=$(sed -n 's/^APP_PORT=//p' .env | tr -d '"\r' | tail -1); port=${port:-8014}
code=""
for _ in $(seq 1 60); do
    code=$(curl -s -m 10 -o /dev/null -w '%{http_code}' "http://127.0.0.1:$port/up" || true)
    [ "$code" = "200" ] && break
    sleep 5
done
if [ "$code" != "200" ]; then
    docker compose logs --tail 40 app < /dev/null
    echo "ERROR: app is not healthy (last code: $code)" >&2
    exit 1
fi

docker compose exec -T app php artisan tutor:import < /dev/null
curl -fsS -m 20 -o /dev/null "http://127.0.0.1:$port/exam/ta"
echo "==> Done. The new version is running."
