pipeline {
    agent any

    environment {
        IMAGE_NAME = "login_app"
        CONTAINER_NAME = "login_app_container"
    }

    stages {

        stage('Clone Code') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/HARINISRI2907/Login.git'
            }
        }

        stage('Build with Maven') {
            steps {
                bat 'mvn clean package'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %IMAGE_NAME% .'
            }
        }

        stage('Remove Old Container') {
            steps {
                bat 'docker rm -f %CONTAINER_NAME% || exit 0'
            }
        }

        stage('Run Docker Container') {
            steps {
                bat 'docker run -d -p 9090:8080 --name %CONTAINER_NAME% %IMAGE_NAME%'
            }
        }
    }

    post {
        success {
            echo ' Application deployed successfully!'
        }
        failure {
            echo 'Build failed!'
        }
    }
}



mvn test
mvn clean package
docker build -t login_app .
docker run -p 8081:8080 login_app
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl delete deployment login-app-deployment
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml







