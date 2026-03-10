FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY centralised_backend /app
EXPOSE 8000
CMD ["sh", "-c", "python -c \"import os,time,psycopg2; h=os.getenv('DB_HOST','localhost'); p=int(os.getenv('DB_PORT','5432')); d=os.getenv('DB_NAME','auth_db'); u=os.getenv('DB_USER','auth_user'); w=os.getenv('DB_PASSWORD','auth_pass');\nfor i in range(60):\n    try:\n        conn=psycopg2.connect(host=h,port=p,dbname=d,user=u,password=w); conn.close(); print('auth db ready'); break\n    except Exception:\n        print('waiting for auth db...'); time.sleep(1)\nelse:\n    raise SystemExit('auth db unavailable')\" && python manage.py migrate && python manage.py collectstatic --noinput && gunicorn auth_service.wsgi:application --bind 0.0.0.0:8000"]
