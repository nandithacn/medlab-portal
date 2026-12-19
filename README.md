# MedLab Report Management Portal (DevOps Project)

A complete end-to-end DevOps project using **Git**, **Jenkins**, **Docker**, and **Kubernetes**.

## Quick Start

1. Push this project to your GitHub repository.
2. Replace `YOUR_DOCKERHUB_USERNAME` and `YOUR_GITHUB_USERNAME` in `Jenkinsfile` and `k8s/deployment.yaml`.
3. Configure `dockerhub-creds` and `kubeconfig-cred` in Jenkins Credentials.
4. Create a Jenkins Pipeline job pointing to this repository's `Jenkinsfile` and trigger a build.
5. Access the deployed application at `http://<YOUR_NODE_IP>:30080`.
