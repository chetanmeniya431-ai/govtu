// CI/CD for govtu.nirmantra.com (GSSSB Prelim Tutor).
// Jenkins needs: Docker on the agent, and the SSH credential "vps-deploy" for the server
// (the same credential the other Nirmantra projects use).
// First-time server setup is done once by scripts/deploy-server.sh; after that every push to main
// is built, tested and deployed by this pipeline.
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        timeout(time: 30, unit: 'MINUTES')
    }

    parameters {
        string(name: 'DEPLOY_HOST', defaultValue: '', description: 'SSH target, e.g. root@203.0.113.10')
        string(name: 'DEPLOY_PATH', defaultValue: '/srv/govtu', description: 'Repo folder on the server')
        string(name: 'HEALTH_URL', defaultValue: 'https://govtu.nirmantra.com/up', description: 'Checked after deploy')
    }

    stages {
        stage('Build image') {
            steps {
                sh 'docker build -f docker/Dockerfile -t govtu:${GIT_COMMIT} .'
            }
        }

        stage('Test') {
            steps {
                // config:clear first so the tests use phpunit.xml (in-memory SQLite).
                // tests/TestCase.php also refuses to run against any other database.
                sh '''
                    docker run --rm --entrypoint sh govtu:${GIT_COMMIT} -c \
                        "cp .env.example .env && php artisan key:generate --force && php artisan config:clear && php artisan test"
                '''
            }
        }

        stage('Deploy') {
            when { branch 'main' }
            steps {
                sshagent(credentials: ['vps-deploy']) {
                    sh '''
                        test -n "$DEPLOY_HOST" || { echo "DEPLOY_HOST is not set"; exit 1; }
                        ssh -o StrictHostKeyChecking=accept-new "$DEPLOY_HOST" "
                            set -e
                            cd '$DEPLOY_PATH'
                            git fetch --quiet origin main
                            git reset --hard origin/main
                            docker compose up -d --build   # compose files come from COMPOSE_FILE in the server .env
                            docker image prune -f
                        "
                    '''
                }
            }
        }

        stage('Health check') {
            when { branch 'main' }
            steps {
                // The app container migrates, imports content and builds assets on start (about 1 minute).
                retry(15) {
                    sleep(time: 8, unit: 'SECONDS')
                    sh 'curl -fsS "$HEALTH_URL" >/dev/null && curl -fsS https://govtu.nirmantra.com/ | grep -q "GSSSB"'
                }
            }
        }
    }

    post {
        always { sh 'docker image rm govtu:${GIT_COMMIT} || true' }
    }
}
