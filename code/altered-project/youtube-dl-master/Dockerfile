# Base image with Python 3.8
FROM python:3.8-slim

# Set working directory inside container
WORKDIR /app

# Install MutPy
RUN pip install --no-cache-dir mutpy hypothesis

# Copy your project files into the container (optional, for static builds)
# COPY . .

# Default command: open a shell
CMD ["/bin/bash"]
