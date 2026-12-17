FROM python:3.14-slim

WORKDIR /app
COPY sensory_dynamics/ sensory_dynamics/
COPY configs/ configs/

ENTRYPOINT ["python", "-m", "sensory_dynamics.demo"]
CMD ["--config", "configs/synthetic.toml", "--output", "runs/synthetic"]
