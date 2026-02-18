FROM python:3.15-rc-alpine

EXPOSE 8000

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1

# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

RUN apk update && apk add --no-cache \
    postgresql-dev python3-dev 

# Install pip requirements
COPY requirements.txt .
RUN python -m pip install -r requirements.txt
ENV VAR1=10 

WORKDIR /app
COPY . /app

# # Switching to a non-root user, please refer to https://aka.ms/vscode-docker-python-user-rights
RUN addgroup -S appuser \
 && adduser -S appuser -G appuser \
 && chown -R appuser:appuser /app
USER appuser

RUN python manage.py collectstatic --noinput

# During debugging, this entry point will be overridden. For more information, please refer to https://aka.ms/vscode-docker-python-debug
# CMD ["gunicorn", "--bind", "0.0.0.0:8000", "myprojectdjango.wsgi"]
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]