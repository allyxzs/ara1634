.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1634 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1634 demo
grafico:
	./bin/ara1634 grafico assets/grafico.svg
serve:
	./bin/ara1634 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1634 grafico /tmp/ara1634-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1634-grafico-check.svg
	./bin/ara1634 demo > /dev/null
	./bin/ara1634 identify exemplo/entrada.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
