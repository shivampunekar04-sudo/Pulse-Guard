"""Compare modulo timestamps to unbounded time under irregular polling."""
from random import Random
from subprocess import check_output

rng = Random(20261230)
t = 2**32-70
active = down = sent = False
last = changed = pressed = t
samples, expected = [], []
for _ in range(10000):
    t += rng.choice([1,1,1,2,2,3,4])
    bit = active ^ (rng.random() < 0.18)
    event = '-'
    if bit != active:
        changed = t
    if t-last > 3:
        changed, down, event = t, False, 'GAP'
    elif bit != down and t >= changed+5:
        down, pressed, sent = bit, t, False
        event = 'PRESS' if bit else 'RELEASE'
    elif down and not sent and t >= pressed+20:
        sent, event = True, 'HOLD'
    active, last = bit, t
    row = f'{t % 2**32},{int(bit)}'
    samples.append(row)
    expected.append(f'{row},{int(down)},{event}')
actual = check_output(['./replay'],input='\n'.join(samples)+'\n',text=True)
assert actual.splitlines()[1:] == expected
print('PASS 10000 irregular samples')
