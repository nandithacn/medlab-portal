pipeline {
    agent any

    environment {
    IMAGE_NAME = "nandithanandu/medlab-portal"
    IMAGE_TAG  = "${BUILD_NUMBER}"
    PATH       = "C:\\Users\\Admin\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin;${env.PATH}"
}
    stages {
        stage('Checkout Code') {
            steps {
                git branch: 'main', url: 'https://github.com/nandithacn/medlab-portal.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} -t ${IMAGE_NAME}:latest ."
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    bat "echo %DOCKER_PASS% | docker login -u %DOCKER_USER% --password-stdin"
                    bat "docker push ${IMAGE_NAME}:${IMAGE_TAG}"
                    bat "docker push ${IMAGE_NAME}:latest"
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(credentialsId: 'kubeconfig-cred', variable: 'KUBECONFIG')]) {
                    bat "powershell -Command \"(Get-Content k8s/deployment.yaml) -replace 'nandithanandu/medlab-portal:latest', '${IMAGE_NAME}:${IMAGE_TAG}' | Set-Content k8s/deployment.yaml\""
                    bat "kubectl apply -f k8s/deployment.yaml"
                    bat "kubectl apply -f k8s/service.yaml"
                    bat "kubectl rollout status deployment/medlab-portal"
                }
            }
        }
    }
}