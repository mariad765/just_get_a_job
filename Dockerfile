FROM python:3.12-slim
WORKDIR /model
COPY --chmod=0444 model.py simulare.py test_simulare.py server.py index.html ./
USER 65534
EXPOSE 8080
CMD ["python", "server.py"]
