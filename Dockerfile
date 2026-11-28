FROM python:3.15
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
ENV API_KEY=hunter2
EXPOSE 22 5000
CMD ["python", "app/server.py"]
