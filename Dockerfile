# Use official Python runtime as base image
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Copy the application code
COPY log_analyzer.py .

# Make script executable
RUN chmod +x log_analyzer.py

# Run the application
CMD ["python", "log_analyzer.py"]
