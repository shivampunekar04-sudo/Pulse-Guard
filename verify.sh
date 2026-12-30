#!/bin/sh
# Run from repository root with GCC or Clang on Linux.
set -eu
make clean
make test CFLAGS="-std=c11 -O1 -g -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all"
python3 test_pair.py
make clean
make replay
