PY ?= python3
VENV = .venv
BIN = $(VENV)/bin

.PHONY: setup analysis test app clean
setup:          ## create a virtualenv and install pinned dependencies
	$(PY) -m venv $(VENV) && $(BIN)/pip install -q -r requirements-dev.txt
analysis:       ## verify data checksum, run SQL queries, write outputs/ (CSV, charts, findings.md)
	$(BIN)/python analysis.py
test:           ## unit + reproducibility tests
	$(BIN)/python -m pytest -q
app:            ## interactive dashboard
	$(BIN)/streamlit run app.py
clean:
	rm -rf outputs/sql outputs/*.png outputs/findings.md .pytest_cache
