# Polling a GPIO

Use a separate Guard per switch. Call configure once, then sample from a
single periodic context. For a pull-up button wired to ground, pass !pin.
Read the tick atomically on narrow CPUs. Avoid sleeping inside the driver.

- Time is monotonic milliseconds modulo 2^32. Use intervals from 1 through
  INT32_MAX. A full counter revolution between reads cannot be detected.
- Debounce measures time since the most recent observed change. A held
  input at boot qualifies just like a fresh press.
- HOLD fires once per filtered press. A pending release still counts as
  pressed. A confirmed release wins a tie with the hold deadline.
- GAP cancels any held state without a RELEASE. Cancel your application
  action on GAP. A still-active input may qualify again after the gap.

For a bench check, log the raw pin and a second pin toggled on PRESS with
a logic analyzer. Compare worst-case contact chatter against polling jitter
before setting thresholds. Choose a realistic human hold time such as
600 ms for trials. The lab uses an accelerated 20 ms example.
