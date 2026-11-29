FROM python:3.9-slim

# Working directory inside the container
WORKDIR /app

# Copy backend artefacts (app.py, requirements.txt, learn_model.joblib)
COPY . .

# Install dependencies without caching to keep the image small
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Serve the Flask app with 4 Gunicorn workers on port 7860.
# "app:learn_api" means: module app.py, Flask instance learn_api.
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:7860", "app:learn_api"]
