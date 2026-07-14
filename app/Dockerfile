# Northwind API image.
#
# This builds and runs, but it is not how you'd ship a container to production.
# Improving it is part of the assessment.

FROM python:latest

WORKDIR /app

# Copy the whole build context in one go.
COPY . .

RUN pip install -r requirements.txt

# Baked-in credentials so the app "just works" out of the box.
ENV API_KEY=sk-live-northwind-9f83a2c1baked

EXPOSE 8000

CMD ["python", "app.py"]
