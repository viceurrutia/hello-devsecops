# Hello DevSecOps - Pipeline CI/CD con Jenkins y Docker

Proyecto de ejemplo (Flask "Hello World") para la Guía 3.1.2 – OCY1102.

## Levantar Jenkins
    docker compose up -d --build
    docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
Abrir http://localhost:8080, pegar la clave, instalar plugins sugeridos y crear el usuario admin.

## Subir el proyecto a Git
    git init && git add . && git commit -m "Proyecto inicial"
    git branch -M main
    git remote add origin <URL_DEL_REPO>
    git push -u origin main

## Crear el pipeline
Nueva tarea > Pipeline > Definition: "Pipeline script from SCM" > SCM: Git >
URL + credenciales > Branch: */main > Script Path: Jenkinsfile > Guardar > Construir ahora.

## Verificar despliegue
    curl http://localhost:5000        # Hello World, Mundo!
    curl http://localhost:5000/health # {"status":"ok"}
