FROM python:3.11-slim

# Install system dependencies
RUN sed -i 's/deb.debian.org/mirrors.aliyun.com/g' /etc/apt/sources.list.d/debian.sources || \
    sed -i 's/deb.debian.org/mirrors.aliyun.com/g' /etc/apt/sources.list && \
    apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    wget \
    build-essential \
    ffmpeg \
    sox \
    libsox-dev \
    espeak-ng \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="/usr/local/bin" sh

# Set environment
ENV PATH="/usr/local/bin:$PATH"
ENV UV_SYSTEM_PYTHON=1

WORKDIR /app

# Install dependencies via uv
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

# Copy project code
COPY app/ ./app/
COPY scripts/ ./scripts/

# Expose port for Gradio
EXPOSE 7860

# Run the webUI
CMD ["uv", "run", "python", "-m", "app.main"]
