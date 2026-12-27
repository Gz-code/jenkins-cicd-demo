pipeline {
    agent any

    environment {
        APP_SERVER = '172.31.4.188'
        APP_USER = 'deploy'
        APP_DIR = '/opt/jenkins-demo'
    }

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '5'))
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh '''
                    python3 -m venv venv

                    venv/bin/pip install \
                        -r requirements.txt

                    venv/bin/python -m py_compile app.py
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    venv/bin/python -m unittest -v test_app.py
                '''
            }
        }

        stage('Deploy') {
            steps {
                sshagent(credentials: ['production-ssh-key']) {
                    sh '''
                        scp -o BatchMode=yes \
                            app.py requirements.txt \
                            ${APP_USER}@${APP_SERVER}:${APP_DIR}/

                        ssh -o BatchMode=yes \
                            ${APP_USER}@${APP_SERVER} "
                                set -e
                                cd ${APP_DIR}

                                python3 -m venv venv

                                venv/bin/pip install \
                                    -r requirements.txt

                                sudo -n /usr/bin/systemctl \
                                    restart jenkins-demo.service
                            "
                    '''
                }
            }
        }

        stage('Verify') {
            steps {
                sshagent(credentials: ['production-ssh-key']) {
                    sh '''
                        ssh -o BatchMode=yes \
                            ${APP_USER}@${APP_SERVER} \
                            "curl --fail --retry 5 \
                            --retry-connrefused \
                            --retry-delay 2 \
                            http://localhost:5000/health"
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Production deployment successful!'
        }

        failure {
            echo 'Production deployment failed!'
        }
    }
}
