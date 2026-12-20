"""Coverage and restart checks for the bounded proof."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from run196 import accounting,atomic,digest,receipt

SRC=Path(__file__).resolve().parent
DEST=SRC.parent/'results/theta_d196'


class CoverTests(TestCase):
    def setUp(self):
        self.meta=json.loads((DEST/'bound.json').read_bytes())
        self.primes=list(map(int,(DEST/'primes.txt').read_text().split()))
        self.release=digest(DEST/'release.json')

    def test_release(self):
        data=json.loads((DEST/'release.json').read_bytes())
        for path in (SRC/'cubic196.c',SRC/'run196.py',DEST/'bound.json',DEST/'primes.txt'):
            self.assertEqual(data[path.name],digest(path))
        audit=json.loads((DEST/'audit.json').read_bytes())
        self.assertEqual(data['input.bin'],audit['input_sha256'])
        self.assertEqual(audit['witness']['ratio'],255)
        self.assertGreater(audit['exponent'],audit['bound_bits'])
        if (DEST/'verified.json').exists():
            record=json.loads((DEST/'verified.json').read_bytes())
            self.assertEqual(accounting(self.meta,record['packets'],self.release,self.primes),[])

    def test_restart(self):
        rows=[receipt(i,self.release,self.primes[64*i:64*i+64]) for i in range(815)]
        def remaining(records):
            return accounting(self.meta,records,self.release,self.primes)
        self.assertEqual(remaining(rows[::-1]),[])
        self.assertEqual(remaining(rows[:315]+rows[316:]),[315])
        with self.assertRaises(AssertionError):
            remaining(rows+[rows[3]])
        with self.assertRaises(AssertionError):
            remaining([dict(rows[3],binding='incorrect')])
        with self.assertRaises(AssertionError):
            remaining([dict(rows[3],count=63)])
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/'test.json'
            atomic(path,rows[0])
            atomic(path,rows[0])
            with self.assertRaises(AssertionError):
                atomic(path,rows[1])
            self.assertEqual(json.loads(path.read_bytes()),rows[0])
