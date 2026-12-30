"""Measure polling phase sensitivity on the supplied 51 ms trace."""
import csv
from subprocess import check_output

with open('bounce.csv') as f:
    samples = f.readlines()
for step in range(1,5):
    for phase in range(step):
        data = ''.join(samples[phase::step])
        lines = check_output(['./replay'],input=data,text=True).splitlines()
        log = [(r['ms'],r['event']) for r in csv.DictReader(lines) if r['event']!='-']
        print(f'period={step} phase={phase}',log)
