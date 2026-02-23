CURRENT_DIRECTORY := $(shell pwd)

start:
	docker-compose up --build  && docker-compose up -d
	docker-compose exec myprojectdjango python manage.py migrate

stop:
	docker-compose stop

status:
	docker-compose ps

shell:
	docker-compose exec myprojectdjango sh

clean:
	docker-compose down --rmi all --volumes --remove-orphans

db:
	docker-compose exec postgres sh

.PHONY: start stop status restart clean build test testwarn migrate fixtures cli tail