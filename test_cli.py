import subprocess
import unittest
from lab import events, run


class Replay(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(events(run('bounce.csv')), [(13,'PRESS'),(33,'HOLD'),(46,'RELEASE')])

    def test_invalid(self):
        for line in ['-1,0','1,2','0,1junk','4294967296,1','1,','1;0']:
            with self.subTest(line=line):
                self.assertEqual(subprocess.run(['./replay'],input=line+'\n',text=True,
                                                capture_output=True).returncode,2)

    def test_gap(self):
        p = subprocess.check_output(['./replay','2','5','2'],text=True,
                                    input='0,1\n2,1\n9,1\n11,1\n')
        self.assertEqual(p.splitlines()[1:],['0,1,0,-','2,1,1,PRESS','9,1,0,GAP','11,1,1,PRESS'])
