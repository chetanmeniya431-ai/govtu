# GSSSB Prelim Tutor (govtu.nirmantra.com)

Short Gujarati tutorials for the GSSSB Class-3 Combined Prelim (Reasoning, Maths, English, Gujarati)
with timed mock tests (−0.25 marking), plus a full course for the Technical Assistant, Class-3 exam
(Advt 456/2026-27) at `/exam/ta`. Laravel 13 · Livewire · Tailwind · MySQL · Docker.

## Run locally
    cp .env.example .env && docker compose up -d      # → http://localhost:8014
English versions of the Technical Assistant Part B pages live in `content-en/` (same file names).
Content lives in `content/{section}/*.md` and `mocks/*.md`. After editing:
    docker compose exec app php artisan tutor:import

## Tests
    docker compose exec app php artisan config:clear && docker compose exec app php artisan test
(The tests refuse to run unless they use the in-memory sqlite database.)

## Deploy (live: https://govtu.nirmantra.com)
1. DNS: add `govtu.nirmantra.com` like the other `*.nirmantra.com` demos (e.g. Cloudflare A record, proxied).
2. First time, as root on the server:
       curl -fsSL https://raw.githubusercontent.com/chetanmeniya431-ai/govtu/main/scripts/deploy-server.sh | bash
   It clones to `/srv/govtu`, writes a production `.env` (random DB passwords, APP_DEBUG=false,
   bound to 127.0.0.1:8014), builds, starts, adds the nginx site and checks the URLs. Safe to re-run.
3. Later deploys: run the tests, push to `main`, then open the Jenkins job `govtu` and click **Build Now**
   (no parameters). It logs in to the host like the other Nirmantra jobs and runs `scripts/deploy.sh`.
   A push alone does not deploy. The job is a simple job like the other Nirmantra ones. Create or repair it on the
   server with `bash scripts/setup-jenkins.sh` (asks for the Jenkins login). `Jenkinsfile` does the same as a Pipeline, if ever needed.
