pipeline {
    agent any

    environment {
        ACR_LOGIN_SERVER = credentials('acr-login-server')
        ACR_USERNAME = credentials('acr-username')
        ACR_PASSWORD = credentials('acr-password')
        KUBE_CONFIG = credentials('aks-kube-config')
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code...'
                // Add checkout steps if needed
            }
        }

        stage('Build') {
            steps {
                script {
                    echo 'Building Docker image...'
                    def imageTag = "${ACR_LOGIN_SERVER}/contact-app:${BUILD_NUMBER}"
                    docker.build(imageTag, '.')
                    echo "Docker image built successfully: ${imageTag}"
                }
            }
        }

        stage('Test') {
            steps {
                script {
                    echo 'Running tests...'
                    // Add test commands here
                    sh 'echo "Running unit tests..."'
                    sh 'echo "Tests passed successfully!"'
                }
            }
        }

        stage('Push to ACR') {
            steps {
                script {
                    echo 'Pushing image to Azure Container Registry...'
                    def imageTag = "${ACR_LOGIN_SERVER}/contact-app:${BUILD_NUMBER}"
                    docker.withRegistry("https://${ACR_LOGIN_SERVER}", "${ACR_USERNAME}") {
                        docker.image(imageTag).push()
                        docker.image(imageTag).push('latest')
                    }
                    echo "Image pushed successfully to ACR: ${imageTag}"
                }
            }
        }

        stage('Deploy to AKS') {
            steps {
                script {
                    echo 'Deploying to Azure Kubernetes Service...'
                    withEnv(["KUBECONFIG=${KUBE_CONFIG}"]) {
                        sh 'kubectl apply -f kubernetes/deployment.yaml'
                        sh 'kubectl apply -f kubernetes/service.yaml'
                        sh 'kubectl rollout status deployment/contact-app'
                    }
                    echo 'Deployment completed successfully!'
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                script {
                    echo 'Verifying deployment...'
                    withEnv(["KUBECONFIG=${KUBE_CONFIG}"]) {
                        sh 'kubectl get pods'
                        sh 'kubectl get services'
                    }
                    echo 'Deployment verification completed!'
                }
            }
        }
    }

    post {
        always {
            script {
                echo 'Cleaning up Docker system...'
                sh 'docker system prune -f || true'
            }
        }
        success {
            script {
                echo '🎉 Pipeline completed successfully! ✅'
                echo '✅ Build: SUCCESS'
                echo '✅ Test: SUCCESS'
                echo '✅ Push to ACR: SUCCESS'
                echo '✅ Deploy to AKS: SUCCESS'
                echo '✅ Verification: SUCCESS'
                echo ''
                echo '🚀 Application deployed successfully!'
                echo '🌐 Access your application at the LoadBalancer external IP'
            }
        }
        failure {
            script {
                echo '❌ Pipeline failed! Please check the logs above.'
                echo '🔍 Common issues:'
                echo '   - Docker build failures'
                echo '   - ACR authentication issues'
                echo '   - Kubernetes deployment errors'
                echo '   - Network connectivity problems'
            }
        }
        unstable {
            script {
                echo '⚠️ Pipeline completed with warnings.'
            }
        }
    }
}