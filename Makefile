install:
	pip install -r requirements.txt

lint:
	flake8 .
	mypy -- .

lint-strict:
	flake8 .
	mypy --strict .

run:
	python pac-man.py config.json

debug:
	python -m pdb pac-man.py config.json

clean:
	find . -path .venv -prune -o -name '__pycache__' -delete ; rm -rf  .mypy_cache ; rm -rf .pytest_cache

.PHONY: install lint lint-strict run debug clean