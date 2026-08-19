pipeline {
    agent any

    environment {
        PROJECT_ID = 'nisarga-505804'
        REGION = 'us-central1'
        REPOSITORY = 'jenkins-images'
        IMAGE_NAME = 'jenkins-cloudrun-poc'
        SERVICE_NAME = 'jenkins-cloudrun-poc'
        IMAGE_URI = "${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPOSITORY}/${IMAGE_NAME}:${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $IMAGE_URI .'
            }
        }

        stage('Push to Artifact Registry') {
            steps {
                sh 'gcloud auth configure-docker ${REGION}-docker.pkg.dev --quiet'
                sh 'docker push $IMAGE_URI'
            }
        }

        stage('Deploy to Cloud Run') {
            steps {
                sh '''
                    gcloud run deploy $SERVICE_NAME \
                      --image $IMAGE_URI \
                      --region $REGION \
                      --platform managed \
                      --allow-unauthenticated
                '''
            }
        }
    }
}
