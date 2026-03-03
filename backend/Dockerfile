FROM python:3.14-slim as base

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /code

COPY ./requirements ./requirements


FROM base as local
ENV SETTINGS=local

RUN pip install --no-cache-dir --upgrade -r /code/requirements/local.txt

COPY alembic.ini alembic.ini
COPY ./alembic ./alembic
COPY ./app ./app

CMD ["uvicorn", "app.asgi:app", "--port", "8000", "--host", "::", "--reload"]
