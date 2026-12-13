.PHONY: setup validate test lint package clean

setup:
	python -m venv .venv
	.venv/bin/pip install pytest ruff

validate:
	python scripts/validate_kit.py

lint:
	ruff check scripts tests

test:
	pytest -v

package:
	python -c "import shutil; shutil.make_archive('dist/appsec-vuln-reference', 'zip', 'skill', 'appsec-vuln-reference')"

clean:
	rm -rf .pytest_cache .ruff_cache dist build *.egg-info
