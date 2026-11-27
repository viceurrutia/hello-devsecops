FROM jenkins/jenkins:lts-jdk17

USER root
# Cliente Docker para que Jenkins ejecute "docker build/run" contra el Docker del host
RUN apt-get update && apt-get install -y --no-install-recommends docker.io \
    && rm -rf /var/lib/apt/lists/*
