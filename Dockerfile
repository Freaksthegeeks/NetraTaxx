FROM python:3.12-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# Install CPU PyTorch first to avoid downloading CUDA libraries.
RUN python -m pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu "$(grep '^torch==' requirements.txt)" \
    && python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip check \
    && python -c "import torch, torch_geometric; from torch_geometric.data import Data; from torch_geometric.nn import GATConv; print(torch.__version__, torch_geometric.__version__)"

COPY backend/ backend/
COPY frontend/ frontend/
CMD ["python", "backend/app.py"]
