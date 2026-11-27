pipeline {
    agent any

    environment {
        IMAGE_NAME     = 'hello-devsecops'
        CONTAINER_NAME = 'hello-devsecops-test'
        APP_PORT       = '5000'
    }

    options {
        timestamps()
        timeout(time: 15, unit: 'MINUTES')
    }

    stages {
        stage('Build') {
            steps {
                echo 'Compilando / construyendo la imagen Docker...'
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }

        stage('Test') {
            steps {
                echo 'Ejecutando pruebas unitarias (pytest) dentro del contenedor...'
                sh 'docker run --rm ${IMAGE_NAME}:${BUILD_NUMBER} python -m pytest -v tests/'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Desplegando en entorno de prueba...'
                sh '''
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d --name ${CONTAINER_NAME} -p ${APP_PORT}:5000 ${IMAGE_NAME}:${BUILD_NUMBER}
                    sleep 3
                    docker exec ${CONTAINER_NAME} python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/health').read())"
                '''
            }
        }
    }

    post {
        success { echo "Pipeline OK. App disponible en http://localhost:${APP_PORT}" }
        failure { echo 'Pipeline FALLIDO. Revisar el log de la etapa que falló.' }
    }
}
