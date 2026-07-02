.PHONY: install run debug clean lint lint-strict

install:
	pip install -r requirements.txt

run:
	python3 a_maze_ing.py config.txt

debug:
	python3 -m pdb a_maze_ing.py config.txt

clean:
	rm -rf __pycache__
	rm -rf .mypy_cache
	rm -rf build

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

build-package: clean
	@echo "Building mazegen package..."
	@pip install build
	@python3 -m build --wheel
	@mv dist/mazegen-*.whl ./
	@rm -rf dist build *.egg-info
	@echo "Package created at root!"