# When slower sampling appears faster

Run `python3 cadence.py` on the same synthetic switch waveform.

| Poll interval | First press by starting phase (ms) |
|---|---|
| 1 ms | 13 |
| 2 ms | 12, 15 |
| 3 ms | 9, 16, 14 |
| 4 ms | No press, repeated GAP |

At phase zero a 3 ms poll sees highs at 3, 6 and 9 ms. It misses
the lows at 4 and 7 ms, so the debounce timer never restarts. The
first press arrives four milliseconds earlier than at 1 kHz. A stable
sequence of observations cannot prove continuous electrical stability.

The default gap limit is inclusive at 3 ms. At 4 ms the driver cancels
qualification every time. Increasing that limit removes the warnings
but cannot recover missed edges.

The separate sweep holds sampling at 1 kHz. A 1 ms threshold accepts
the dropout at 19–20 ms as a release. With 11 ms, the dropout instead
interrupts initial qualification, delaying PRESS until 32 ms and leaving
too little time for HOLD. These results describe one constructed trace.
