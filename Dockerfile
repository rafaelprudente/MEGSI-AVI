FROM python:3

WORKDIR /usr/src/app

EXPOSE 8500 8501 8502

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY ./dashboard ./dashboard
COPY ./data ./data
COPY ./run.sh ./run.sh

RUN chmod -R 775 /usr/src/app/dashboard /usr/src/app/data
RUN chmod +x run.sh

CMD ["./run.sh"]
