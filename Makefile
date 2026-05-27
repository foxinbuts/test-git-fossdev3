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

test:
	pytest tests/

clean:
	rm -rf __pycache__ .pytest_cache

# Цель для запуска product service из корневой директории проекта.
run-product:
	@echo "Starting Product Service on port $(PRODUCT_PORT)..."
	@echo "PRODUCT_SERVICE_URL is set to: $(PRODUCT_SERVICE_URL)"
	cd product_service && poetry run uvicorn product_service.main:app --host 127.0.0.1 --port $(PRODUCT_PORT)
