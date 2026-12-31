install:
	pip install -r requirements.txt

lint:
	@flake8 .
	@mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	@flake8 .
	@mypy . --strict --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

run:
	python pac-man.py config.json

debug:
	python -m pdb pac-man.py config.json

clean:
	@find . -path ./.venv -prune -o -type d -name __pycache__ -exec rm -rf {} +
	@rm -rf .mypy_cache .pytest_cache

.PHONY: install lint lint-strict run debug clean