#!/bin/sh
set -e

# Cold start: create .env and app key if missing.
[ -f .env ] || cp .env.example .env
rm -f bootstrap/cache/config.php bootstrap/cache/routes-*.php
grep -q '^APP_KEY=base64' .env || php artisan key:generate --force

mkdir -p storage/framework/cache storage/framework/sessions storage/framework/views storage/logs bootstrap/cache
chown -R www-data:www-data storage bootstrap/cache
chmod -R 775 storage bootstrap/cache

[ -d vendor/laravel ] || composer install --no-interaction --prefer-dist --optimize-autoloader
[ -d node_modules/vite ] || npm install

echo "Waiting for database, then migrating..."
until php artisan migrate --force; do
    sleep 2
done
php artisan db:seed --force

echo "Building assets..."
npm run build

php artisan config:cache
php artisan route:cache
php artisan view:cache

exec "$@"
