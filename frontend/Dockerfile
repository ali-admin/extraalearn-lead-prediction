FROM python:3.9-slim

WORKDIR /app

COPY . .

RUN pip3 install -r requirements.txt

# Streamlit on port 8501, bound to all interfaces so it is reachable from outside the container.
# XSRF protection is disabled so the Codespace-forwarded URL works for single/batch inference demos.
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.enableXsrfProtection=false"]
