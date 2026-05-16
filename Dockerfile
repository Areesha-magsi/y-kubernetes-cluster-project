# 1. Base image set kar rahe hain (Python ka chota version)
FROM python:3.9-slim

# 2. Container ke andar ek folder bana rahe hain jahan code rahega
WORKDIR /app

# 3. requirements.txt ko pehle andar copy kar rahe hain
COPY requirements.txt .

# 4. Flask ko install kar rahe hain container ke andar
RUN pip install --no-cache-dir -r requirements.txt

# 5. Apni app.py file ko container ke andar copy kar rahe hain
COPY app.py .

# 6. Container ko batana ki app port 5000 par chalegi
EXPOSE 5000

# 7. App ko chalane ki final command
CMD ["python", "app.py"]