FROM python:3.9-slim

RUN useradd -d /home/ctf -m -s /bin/bash ctf

WORKDIR /home/ctf

COPY server.py .

RUN chown -R ctf:ctf /home/ctf

USER ctf

EXPOSE 1337

CMD ["python3", "-u", "server.py"]