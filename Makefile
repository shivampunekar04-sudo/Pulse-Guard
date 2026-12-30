CFLAGS = -std=c11 -Wall -Wextra -Werror -pedantic
PYTHON ?= python3

replay test_guard exhaustive: %: %.c guard.c guard.h
	$(CC) $(CFLAGS) $< guard.c -o $@

.PHONY: test clean
test: replay test_guard exhaustive
	./test_guard
	./exhaustive
	$(PYTHON) -m unittest test_cli
	$(PYTHON) jitter.py
	$(PYTHON) generate.py | diff bounce.csv -
	$(PYTHON) sweep.py | diff sweep.csv -

clean:
	rm -f replay test_guard exhaustive
