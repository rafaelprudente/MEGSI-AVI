#!/bin/bash

find . -name "._*" -delete

docker stop megsi-avi-dashboards

docker rm megsi-avi-dashboards

docker rmi rafaelrpsantos/megsi-avi-dashboards

docker build -t rafaelrpsantos/megsi-avi-dashboards .

#docker run -p 8500:8500 -p 8501:8501 -p 8502:8502 -d --rm --name megsi-avi-dashboards rafaelrpsantos/megsi-avi-dashboards
