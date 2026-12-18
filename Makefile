.PHONY: test lint demo
test:
	python -m pytest -q
lint:
	python -m ruff check .
demo:
	python -m comprehension_debt.cli demo all
