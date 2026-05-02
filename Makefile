# Practice makefile. Added target for structure

.PHONY: structure test clean

structure:
	@echo "Creating project structure..."
	mkdir -p src tests docs

test:
	pytest tests/

clean:
	rm -rf __pycache__ .pytest_cache
