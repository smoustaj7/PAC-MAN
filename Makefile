install:
	pip install -r requirements.txt

lint:
	flake8 .
	mypy .

lint-strict:
	flake8 .
	mypy --strict.

run:
	python pac-man.py config.json

debug:
	python -m pdb pac-man.py config.json

clean:
	rm -rf *.pyc __pycache__ .mypy_cache .pytest_cache

.PHONY: install lint lint-strict run debug clean