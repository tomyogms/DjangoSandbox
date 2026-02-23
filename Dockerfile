FROM python:3.13-alpine

EXPOSE 8000

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1

# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

RUN apk update && apk add --no-cache \
    postgresql-dev python3-dev build-base libffi-dev 

# Install Poetry and project dependencies
RUN python -m pip install --no-cache-dir poetry==2.3.2
ENV POETRY_VIRTUALENVS_CREATE=false

COPY pyproject.toml ./
RUN poetry install --no-interaction --no-ansi --no-root --with dev

WORKDIR /app
COPY . /app

# # Switching to a non-root user, please refer to https://aka.ms/vscode-docker-python-user-rights
RUN addgroup -S appuser \
 && adduser -S appuser -G appuser \
 && chown -R appuser:appuser /app
USER appuser

RUN poetry run python manage.py collectstatic --noinput

# During debugging, this entry point will be overridden. For more information, please refer to https://aka.ms/vscode-docker-python-debug
# CMD ["gunicorn", "--bind", "0.0.0.0:8000", "myprojectdjango.wsgi"]
CMD ["poetry", "run", "python", "manage.py", "runserver", "0.0.0.0:8000"]