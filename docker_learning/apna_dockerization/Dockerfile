FROM python:3.12-slim

# ENV MONGO_DB_USERNAME=admin \
#     MONGO_DB_PWD=qwerty

WORKDIR /prg

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY prg.py .

EXPOSE 8000
CMD ["uvicorn", "prg:app", "--host", "0.0.0.0", "--port", "8000"]

