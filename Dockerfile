# Dockerfile

FROM python:3.10-slim 

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# *** THE NEW, SHELL-FORM CMD ***
CMD python etl_project/src/main.py