"""Optional offscreen GUI integration test. Run after make replay."""
import os
os.environ['QT_QPA_PLATFORM'] = 'offscreen'
import sys
sys.argv.append('--capture')
import scope

assert 'HOLD at 33 ms' in scope.status.text()
scope.boxes[0].setValue(1)
assert scope.status.text().count('PRESS at') == 2
scope.boxes[0].setValue(11)
assert 'HOLD at' not in scope.status.text()
print('PASS interactive threshold changes')
