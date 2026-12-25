pipeline {
    agent any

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
                echo 'Downloading source code from GitHub'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Installing application dependencies'

                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                    venv/bin/python -m py_compile app.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running automated tests'

                sh '''
                    venv/bin/python -m unittest -v test_app.py
                '''
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying application to EC2'

                sh '''
                    cp app.py requirements.txt /opt/jenkins-demo/

                    python3 -m venv /opt/jenkins-demo/venv

                    /opt/jenkins-demo/venv/bin/pip install \
                        -r /opt/jenkins-demo/requirements.txt

                    sudo /usr/bin/systemctl restart jenkins-demo.service
                '''
            }
        }

        stage('Verify') {
            steps {
                echo 'Checking application health'

                sh '''
                    curl --fail --retry 5 --retry-connrefused \
                        --retry-delay 2 \
                        http://localhost:5000/health
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the console logs.'
        }
    }
}
