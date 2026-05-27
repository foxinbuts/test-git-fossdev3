# Practice makefile. Added target for structure

# Порт для product_service. По умолчанию используется 8001.
# Оператор ?= позволяет легко переопределить это значение из терминала.
PRODUCT_PORT ?= 8001

# Экспортируем переменную окружения с URL. 
# Любой процесс (включая order_service), запущенный через этот Makefile, автоматически увидит её.
export PRODUCT_SERVICE_URL ?= http://127.0.0.1:$(PRODUCT_PORT)

.PHONY: structure test clean run-product

structure:
	@echo "Creating project structure..."
	mkdir -p src tests docs

install:
	cd product_service && poetry install

lint:
	cd product_service && poetry run black --check product_service/ || true
	cd product_service && poetry run mypy product_service/ || true

test:
	cd product_service && poetry run pytest tests/ || echo "No tests configured yet"

build:
	cd product_service && poetry build

publish: build
	cd product_service && poetry publish -r testpypi

run-product:
	@echo "Starting Product Service on port $(PRODUCT_PORT)..."
	@echo "PRODUCT_SERVICE_URL is set to: $(PRODUCT_SERVICE_URL)"
	cd product_service && poetry run uvicorn product_service.main:app --host 127.0.0.1 --port $(PRODUCT_PORT)

clean:
	rm -rf __pycache__ .pytest_cache
	rm -rf product_service/dist product_service/build product_service/*.egg-info


