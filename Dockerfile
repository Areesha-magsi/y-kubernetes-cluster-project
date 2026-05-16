# Use an official lightweight Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the dependencies file into the container
COPY requirements.txt .

# Install packages specified in requirements.txt without caching download files
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code into the container
COPY app.py .

# Make port 5000 available to the network outside this container
EXPOSE 5000

# Run the application when the container launches
CMD ["python", "app.py"]