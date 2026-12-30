#!/bin/bash
# =============================================================
# Creates (or repairs) the Jenkins job "govtu", in the same way as the other Nirmantra jobs:
# a simple job that logs in to the host over SSH and deploys. No parameters, only "Build Now".
#
# Run ON THE SERVER as root. It asks for your Jenkins user name and password (nothing is saved):
#   cd /srv/govtu && git pull --ff-only origin main && bash scripts/setup-jenkins.sh
#
# Safe to run again. An old "govtu" job of another type is renamed and switched off, not deleted.
# =============================================================
set -euo pipefail

JOB="govtu"
DIR="/srv/govtu"
HOST_IP="172.17.0.1"
CONTAINER="jenkins"

say() { echo; echo "==> $*"; }
die() { echo "    ERROR: $*" >&2; exit 1; }

# -------------------------------------------------------------
say "1/4 Checks"
command -v docker >/dev/null || die "docker not found. Run this on the server, as root."
docker ps --format '{{.Names}}' | grep -qx "$CONTAINER" || die "container '$CONTAINER' is not running. Try: docker start $CONTAINER"
port=$(docker port "$CONTAINER" 8080/tcp 2>/dev/null | head -1 | sed 's/.*://' || true)
URL="http://127.0.0.1:${port:-8080}"
echo "    Jenkins: $URL"

# The job can only work if the Jenkins container may log in to this server and finds the site there.
if ! docker exec "$CONTAINER" ssh -o StrictHostKeyChecking=accept-new -o BatchMode=yes -o ConnectTimeout=15 \
        "root@$HOST_IP" "test -f $DIR/scripts/deploy.sh && test -f $DIR/.env" < /dev/null; then
    die "Jenkins cannot log in to root@$HOST_IP, or $DIR is not set up (run scripts/deploy-server.sh once). Nothing was changed."
fi
echo "    Jenkins can log in to the server and finds $DIR"

# -------------------------------------------------------------
say "2/4 Log in to Jenkins"
read -r  -p "    Jenkins user name: " user < /dev/tty
read -rs -p "    Jenkins password (not shown): " pass < /dev/tty; echo
tmp=$(mktemp -d); chmod 700 "$tmp"
trap 'rm -rf "$tmp"' EXIT
# Password goes in a private temporary file, so it is not visible in the process list.
esc() { printf '%s' "$1" | sed 's/[\\"]/\\&/g'; }
printf 'user = "%s:%s"\n' "$(esc "$user")" "$(esc "$pass")" > "$tmp/auth"
unset pass
api()  { curl -sS -m 30 -K "$tmp/auth" -b "$tmp/cookies" -c "$tmp/cookies" "$@"; }
code() { api -o /dev/null -w '%{http_code}' "$@"; }

status=$(code "$URL/api/json" || true)
[ "$status" = "200" ] || die "login failed (HTTP $status). Check the user name and password. Nothing was changed."
crumb=$(api "$URL/crumbIssuer/api/json" || true)
field=$(sed -n 's/.*"crumbRequestField":"\([^"]*\)".*/\1/p' <<< "$crumb")
value=$(sed -n 's/.*"crumb":"\([^"]*\)".*/\1/p' <<< "$crumb")
post() { code -X POST -H "${field:-X-No-Crumb}: ${value:-none}" "$@"; }
echo "    logged in"

# -------------------------------------------------------------
say "3/4 Job '$JOB'"
cat > "$tmp/job.xml" <<XML
<?xml version='1.1' encoding='UTF-8'?>
<project>
  <description>Deploy govtu.nirmantra.com. Click Build Now.</description>
  <keepDependencies>false</keepDependencies>
  <properties/>
  <scm class="hudson.scm.NullSCM"/>
  <canRoam>true</canRoam>
  <disabled>false</disabled>
  <blockBuildWhenDownstreamBuilding>false</blockBuildWhenDownstreamBuilding>
  <blockBuildWhenUpstreamBuilding>false</blockBuildWhenUpstreamBuilding>
  <triggers/>
  <concurrentBuild>false</concurrentBuild>
  <builders>
    <hudson.tasks.Shell>
      <command>ssh -o StrictHostKeyChecking=accept-new -o BatchMode=yes -o ConnectTimeout=15 -o ServerAliveInterval=30 root@$HOST_IP &quot;set -e; cd $DIR; git fetch origin main; git reset --hard origin/main; bash scripts/deploy.sh&quot;</command>
    </hudson.tasks.Shell>
  </builders>
  <publishers/>
  <buildWrappers/>
</project>
XML
xml=(-H "Content-Type: application/xml" --data-binary "@$tmp/job.xml")

old=""
exists=$(api -o "$tmp/old.xml" -w '%{http_code}' "$URL/job/$JOB/config.xml")
case "$exists" in
    200|404) ;;
    *) die "cannot read the job (HTTP $exists). Nothing was changed." ;;
esac
if [ "$exists" = "200" ] && grep -q '^<project>' "$tmp/old.xml"; then
    r=$(post "${xml[@]}" "$URL/job/$JOB/config.xml")
    [ "$r" = "200" ] || die "could not update the job (HTTP $r)"
    echo "    updated"
else
    if [ "$exists" = "200" ]; then
        old="$JOB-old-$(date +%Y%m%d-%H%M%S)"
        r=$(post "$URL/job/$JOB/confirmRename?newName=$old")
        case "$r" in 200|302) ;; *) die "could not rename the old job (HTTP $r). Nothing was changed." ;; esac
        echo "    old job kept as '$old'"
    fi
    r=$(post "${xml[@]}" "$URL/createItem?name=$JOB")
    if [ "$r" != "200" ]; then
        [ -z "$old" ] || { post "$URL/job/$old/confirmRename?newName=$JOB" >/dev/null || true; echo "    old job name put back"; }
        die "could not create the job (HTTP $r)"
    fi
    echo "    created"
    if [ -n "$old" ]; then
        r=$(post "$URL/job/$old/disable" || true)
        case "$r" in 200|302) echo "    old job switched off" ;; *) echo "    WARNING: could not switch off '$old' (HTTP $r)" ;; esac
    fi
fi

# -------------------------------------------------------------
say "4/4 Check"
api "$URL/job/$JOB/config.xml" > "$tmp/new.xml"
grep -q 'scripts/deploy.sh' "$tmp/new.xml" || die "the job does not have the deploy command"
if grep -q 'ParametersDefinitionProperty' "$tmp/new.xml"; then die "the job still asks for parameters"; fi
echo "    OK: no parameters"
echo
echo "    Done. Open https://jenkins.nirmantra.com/job/$JOB/ and click Build Now."
