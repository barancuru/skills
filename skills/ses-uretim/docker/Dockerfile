# CPU-only offline Docker image for FreyaTTS-small + VoxCPM2 AudioVAE.
# Place verified PyTorch CPU wheels in ./tekerlek and upstream Apache-2.0 source in ./kod.
# See docker/README.md for exact upstream revisions.
FROM python:3.12-slim
COPY tekerlek /tekerlek
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu /tekerlek/*.whl numpy
RUN pip install --no-cache-dir --only-binary :all: einops soundfile safetensors pydantic
COPY kod /kod
ENV PYTHONPATH=/kod HF_HUB_OFFLINE=1
