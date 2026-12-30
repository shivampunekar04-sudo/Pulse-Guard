"""Check that releasing A cannot restart B's hold timer."""
from subprocess import check_output
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    binary = tmp + '/pair'
    check_output(['cc','-std=c11','-Wall','-Werror','pair.c','guard.c','-o',binary])
    assert check_output([binary],text=True).splitlines() == [
        '4 A=1 B=0', '5 A=0 B=1', '11 A=2 B=0', '13 A=0 B=3', '17 A=0 B=2']
print('PASS mixed polarity and overlapping holds')
