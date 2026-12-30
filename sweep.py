from lab import run, events

print('debounce_ms,presses,holds,first_press_ms')
for delay in range(1,13):
    log = events(run('bounce.csv',delay))
    presses = [t for t,e in log if e=='PRESS']
    print(delay,len(presses),sum(e=='HOLD' for _,e in log),
          presses[0] if presses else '',sep=',')
