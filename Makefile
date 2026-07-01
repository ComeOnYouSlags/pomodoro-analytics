.PHONY: run add remove update install lock

run:
	poetry run uvicorn main:app --reload

install:
	poetry install

add:
	@read -p "Package name: " package; \
	poetry add $$package

remove:
	@read -p "Package name: " package; \
	poetry remove $$package

update:
	poetry update

lock:
	poetry lock