#include "guard.h"

bool configure(Guard *g, uint32_t debounce, uint32_t hold, uint32_t max_gap){
    if (!g || !debounce || !hold || !max_gap ||
        debounce > INT32_MAX || hold > INT32_MAX || max_gap > INT32_MAX)
        return false;
    *g = (Guard){.debounce=debounce, .hold=hold, .max_gap=max_gap};
    return true;
}

Event sample(Guard *g, uint32_t now, bool active){
    bool gap = g->started && (uint32_t)(now-g->last) > g->max_gap;
    if (!g->started || gap || active != g->raw)
        g->changed = now;
    g->started = true;
    g->raw = active;
    g->last = now;
    if (gap){
        // Cancel stale state. The new sample starts fresh qualification.
        g->down = g->notified = false;
        return GAP;
    }
    if (active != g->down && (uint32_t)(now-g->changed) >= g->debounce){
        g->down = active;
        g->pressed = now;
        g->notified = false;
        return active ? PRESS : RELEASE;
    }
    // Hold refers to the filtered state, including pending release.
    if (g->down && !g->notified && (uint32_t)(now-g->pressed) >= g->hold){
        g->notified = true;
        return HOLD;
    }
    return QUIET;
}
