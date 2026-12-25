FROM python:3.12-slim
WORKDIR /model
COPY --chmod=0444 model.py .
USER 65534
CMD ["python", "model.py"]
