FROM python:3.12-slim

RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY --chown=user pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

COPY --chown=user . .

ENV PATH="/app/.venv/bin:$PATH"

CMD ["uv", "run", "python", "main.py"]
