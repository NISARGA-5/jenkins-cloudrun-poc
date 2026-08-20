pipeline {
    agent any

    environment {
        PROJECT_ID = 'nisarga-505804'
        REGION = 'us-central1'
        REPOSITORY = 'jenkins-images'
        IMAGE = 'jenkins-cloudrun-poc'
        SERVICE = 'jenkins-cloudrun-poc'
    }

    stages {

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                      -t ${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPOSITORY}/${IMAGE}:${BUILD_NUMBER} .
                '''
            }
        }

        stage('Push to Artifact Registry') {
            steps {
                sh '''
                    gcloud auth configure-docker ${REGION}-docker.pkg.dev --quiet

                    docker push \
                      ${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPOSITORY}/${IMAGE}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Deploy to Cloud Run') {
            steps {
                sh '''
                    gcloud run deploy ${SERVICE} \
                      --image ${REGION}-docker.pkg.dev/${PROJECT_ID}/${REPOSITORY}/${IMAGE}:${BUILD_NUMBER} \
                      --region ${REGION} \
                      --platform managed \
                      --allow-unauthenticated
                '''
            }
        }
    }
}
