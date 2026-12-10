
FROM python:3.14


WORKDIR /openapiapp


COPY ./requirements.txt /openapiapp/requirements.txt


RUN pip install --no-cache-dir --upgrade -r /openapiapp/requirements.txt


COPY main.py ./


CMD ["fastapi", "run", "main.py", "--port", "80"]