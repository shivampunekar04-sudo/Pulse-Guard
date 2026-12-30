"""Inspect a uniformly sampled trace or capture the running widget."""
import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QSpinBox, QGraphicsView, QGraphicsScene)
from PyQt5.QtGui import QColor, QPen, QFont
from lab import run, events

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle('Pulse-Guard')
layout = QVBoxLayout(window)
layout.setContentsMargins(28,24,28,24)
window.setStyleSheet("QWidget { background:#132333; color:#ecf4fb; font:16px sans-serif }"
                     "QSpinBox { background:#263d52; padding:5px }")
title = QLabel("Pulse-Guard    /    GPIO replay")
title.setStyleSheet("font:bold 26px sans-serif")
layout.addWidget(title)
controls = QHBoxLayout()
layout.addLayout(controls)
boxes = []
for label, initial in [('Debounce (ms)',5),('Hold (ms)',20),('Max gap (ms)',3)]:
    controls.addWidget(QLabel(label))
    box = QSpinBox()
    box.setRange(1,1000)
    box.setValue(initial)
    controls.addWidget(box)
    boxes.append(box)
scene = QGraphicsScene(0,0,940,330)
view = QGraphicsView(scene)
view.setMinimumSize(950,345)
layout.addWidget(view)
status = QLabel()
layout.addWidget(status)


def label(x,y,s,color):
    item = scene.addSimpleText(s,QFont('monospace',12))
    item.setBrush(QColor(color))
    item.setPos(x,y)


def refresh():
    rows = run('bounce.csv', *(b.value() for b in boxes))
    scene.clear()
    for i in range(0,51,5):
        x = 102 + 16*i
        scene.addLine(x,45,x,280,QPen(QColor('#395268')))
        label(x-5,285,str(i),'#b1c6da')
    label(24,285,'ms','#b1c6da')
    for key,y,color in [('raw',145,'#ffbf69'),('filtered',260,'#50e3c2')]:
        label(8,y-49,key,color)
        pen = QPen(QColor(color),3)
        last = y
        for i,row in enumerate(rows):
            x = 102+16*i
            level = y-70*int(row[key])
            scene.addLine(x,last,x,level,pen)
            if i<50:
                scene.addLine(x,level,x+16,level,pen)
            last = level
    for t,event in events(rows):
        x = 102+16*t
        scene.addLine(x,36,x,275,QPen(QColor('#d1def0'),1))
        label(x-36,9,f'{event} {t}', '#ffffff')
    status.setText('bounce.csv    •    simulated input    •    1 kHz    •    ' +
                   '   /   '.join(f'{e} at {t} ms' for t,e in events(rows)))


for box in boxes:
    box.valueChanged.connect(refresh)
refresh()
window.show()
if '--capture' in sys.argv:
    app.processEvents()
    assert window.grab().save('Pulse-Guard.png')
else:
    sys.exit(app.exec_())
