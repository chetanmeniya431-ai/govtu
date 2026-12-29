// Deploy job for govtu.nirmantra.com. Open the job and click "Build Now": no parameters.
// Works like the other Nirmantra jobs: Jenkins runs in a container on the same server and logs in
// to the host (172.17.0.1) with its own SSH key. The build itself runs on the host, because the
// Jenkins container has no docker command. Tests are run locally before pushing.
pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        timeout(time: 30, unit: 'MINUTES')
    }

    stages {
        stage('Deploy') {
            steps {
                sh '''
                    ssh -o StrictHostKeyChecking=accept-new -o BatchMode=yes -o ConnectTimeout=15 \
                        -o ServerAliveInterval=30 root@172.17.0.1 \
                        "set -e; cd /srv/govtu; git fetch origin main; git reset --hard origin/main; bash scripts/deploy.sh"
                '''
            }
        }
    }
}
