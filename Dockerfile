# ---------- Build stage ----------
FROM python:3.12-slim AS builder

WORKDIR /build

# Create Python virtual environment
RUN python -m venv /venv

ENV PATH="/venv/bin:$PATH"

# Copy requirements first for better Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Download the NLTK data required by EvolvusOS
RUN python -c "import nltk; \
    nltk.download('punkt', download_dir='/venv/nltk_data'); \
    nltk.download('punkt_tab', download_dir='/venv/nltk_data')"


# ---------- Runtime stage ----------
FROM python:3.12-slim

WORKDIR /app

# Copy the completed virtual environment
COPY --from=builder /venv /venv

# Copy the EvolvusOS source code
COPY apis/ ./apis/
COPY moderation/ ./moderation/
COPY main.py .

# Use the virtual environment
ENV PATH="/venv/bin:$PATH"

# Tell NLTK where its data is located
ENV NLTK_DATA="/venv/nltk_data"

# Make Python output appear immediately in Portainer logs
ENV PYTHONUNBUFFERED=1

# Prevent Python from creating .pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# Create an unprivileged user
RUN useradd --create-home --uid 1000 evolvus && \
    chown -R evolvus:evolvus /app

# Run as the non-root user
USER evolvus

# Start EvolvusOS
CMD ["python", "main.py"]
