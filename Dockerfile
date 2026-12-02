FROM python:3.12-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends iputils-ping \
 && rm -rf /var/lib/apt/lists/* \
 && pip install --no-cache-dir flask==3.0.3 \
 && useradd -m -s /bin/bash ctf

WORKDIR /app
COPY app/app.py /app/app.py
COPY flag.txt /flag.txt
RUN chown root:root /flag.txt && chmod 444 /flag.txt

USER ctf
EXPOSE 5000
CMD ["python", "/app/app.py"]
