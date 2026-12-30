#ifndef GUARD_H
#define GUARD_H
#include <stdbool.h>
#include <stdint.h>

typedef enum { QUIET, PRESS, RELEASE, HOLD, GAP } Event;
typedef struct {
    uint32_t debounce, hold, max_gap;
    uint32_t last, changed, pressed;
    bool started, raw, down, notified;
} Guard;

// Times in ms. Only sample after successful configuration.
bool configure(Guard *g, uint32_t debounce, uint32_t hold, uint32_t max_gap);
Event sample(Guard *g, uint32_t now, bool active);
#endif
