"""Precision pilot tests that do not contact Chatelet."""
from io import StringIO
from unittest import TestCase

import ast
import json
import numpy as np

from model189 import compare
from cost190 import estimate
import pilot189
import pilot190
from probe189 import parse
from trace187 import P
from trace_basis189 import COLUMNS, SLOPES, features, sample_transforms, recover
from sage.all import ZZ, matrix
from y_lines import read_values, invariants, interpolation, orbits, line_indices, rank_test


class PilotTests(TestCase):
    def test_manifests(self):
        for run in (pilot189,pilot190):
            files = run.package()
            self.assertEqual(files["inputs.json"],(run.RESULTS/"inputs.json").read_bytes())
            tree = ast.parse(files["probe189.py"])
            plan, = [node.value for node in tree.body if isinstance(node,ast.Assign)
                     and getattr(node.targets[0],"id","")=="PLAN"]
            self.assertEqual(ast.literal_eval(plan),run.PLAN)
            script = files["pilot.m"]
            self.assertIn(b"assert WIsZero(XRes(x, DN));",script)
            self.assertIn(b"assert ScaleDiff(Ue,J,Ve,H);",script)
            self.assertIn(b"assert ScaleDiff(Ue,H,Ve,G);",script)
            self.assertIn(b"assert WIsZero(WSub(WRightZ(C,W3),JS));",script)

    def test_reduction(self):
        def model(n,x):
            return StringIO(f"""ly_p := 673;
ly_N := {n};
ly_good := [1];
ly_fibs := [[1,2,3]];
ly_G44 := [[{x}]];
ly_Lfib := [[2]];
ly_Laur := [[3]];
ly_LaurHdr := [[4]];
""")
        self.assertEqual(compare(model(213,7),model(852,7+P**213))["ly_G44"],1)
        with self.assertRaises(AssertionError):
            compare(model(213,7),model(852,7+P**212))

    def test_record(self):
        data = {"label":[1,0],"z":list(range(17))}
        z = [x+P**213 for x in data["z"]]
        prefix = "V|852|1|1|0|1|10.11|20.47|30.10|60.68|"
        args = pilot189.PLAN["a852"],data
        self.assertEqual(parse(prefix+str(z),*args)["z"],z)
        for bad in [prefix.replace("852","672")+str(z),prefix+str(z[:-1]),
                    prefix+str([P**212]+z[1:]),prefix+str([P**852]+z[1:]),
                    prefix.replace("|0|1|10","|0|0|10")+str(z)]:
            with self.assertRaises(AssertionError):
                parse(bad,*args)

    def test_closed_results(self):
        self.assertEqual(estimate(),json.loads((pilot190.RESULTS/"cost.json").read_text()))


class CubicTests(TestCase):
    def test_selection(self):
        _,values = read_values()
        points = values[line_indices(*SLOPES)]
        h = invariants(points,interpolation(),orbits())
        self.assertEqual(rank_test(h),COLUMNS)
        V,T = sample_transforms(P)
        W = matrix(ZZ,points[3].tolist())
        actual = features(W,V,T,P)
        self.assertEqual(actual.column(0).list(),[1]+[0]*16)
        np.testing.assert_array_equal(np.array(actual[:,1:].transpose(),dtype=np.int64),
                                      h[3,np.array(COLUMNS[1:])-1])

    def test_singular(self):
        A = matrix(ZZ,257,257)
        with self.assertRaises(ZeroDivisionError):
            recover(A,A,2)
