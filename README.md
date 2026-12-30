# Pulse-Guard

Can one switch press register twice? Replay a bouncing contact through a
nonblocking C11 state machine and inspect the filtered signal.

## Run on Linux

Install a C11 compiler, GNU Make, diff and Python 3.9+. From the repo root:

```sh
make test
./replay 5 20 3 < bounce.csv | grep -v ',-$'
python3 sweep.py
python3 cadence.py
```

Expected output for the replay command:

```csv
ms,raw,filtered,event
13,1,1,PRESS
33,1,1,HOLD
46,0,0,RELEASE
```

Arguments are debounce, hold and maximum polling interval in ms.
Input is headerless LF text, one unsigned 32-bit tick and a logical
0 or 1 separated by a comma. The replay exits 2 for malformed rows,
so discard partial output on failure.

For the interactive view install PyQt5 in your Python environment and run
`python3 scope.py`. The viewer uses the bundled 51-sample fixture.
Try changing debounce from 5 to 1. Use `python3 test_scope.py` to check
the controls offscreen and capture Pulse-Guard.png.

## Verification

`make test` checks configuration and rollover, compares 65,536 short
traces against a shift register, replays 10,000 irregular samples,
tests the CLI and checks both CSV fixtures. Run `sh verify.sh` for
UBSan and an additional two-channel test.

See [sampling results](FINDINGS.md) and [GPIO integration](PORTING.md).
All observations are host simulations. No physical switch or MCU was tested.
