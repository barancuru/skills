# CPU-only offline image for FreyaTTS-small + VoxCPM2 AudioVAE.
# Build with hazirla.sh: it downloads the pinned files into tekerlek/ and kod/ and verifies their SHA-256.
FROM python:3.12-slim
COPY tekerlek /tekerlek
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu /tekerlek/*.whl numpy==2.5.5
RUN pip install --no-cache-dir --only-binary :all: einops==0.8.2 soundfile==0.14.0 safetensors==0.8.0 pydantic==2.14.4 huggingface_hub==2.5.0
COPY kod /kod
ENV PYTHONPATH=/kod HF_HUB_OFFLINE=1
