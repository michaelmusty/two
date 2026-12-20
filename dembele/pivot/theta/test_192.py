from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import json

import campaign192 as q
import campaign191 as c


class SchedulingTests(TestCase):
    def test_partition(self):
        done = c.SEEDS | c.FIRST | {(0,6),(0,7)}
        jobs = [dict(meta=dict(k=0,lo=6,hi=21),count=2),
                dict(meta=dict(k=3,lo=5,hi=20),count=0)]
        future = q.reserve(done,jobs)
        keys = [(k,i) for k,a,b in future for i in range(a,b+1)]
        self.assertEqual(len(set(keys)),len(keys))
        self.assertTrue(done.isdisjoint(keys))
        self.assertEqual(len(keys),3855-34-32)
        self.assertEqual(future[0],(0,22,37))
        with self.assertRaises(AssertionError):
            q.reserve(done,jobs+jobs)

    def test_monitor(self):
        start = (0,400,12,41,0,0,13)
        end = (7200,464,12,41,0,0,13)
        report = q.assess([start,end],26)
        self.assertEqual(report["points_per_hour"],32)
        self.assertFalse(report["holds"])
        for pos,v,why in [(0,7199,"monitoring"),(1,445,"throughput"),(2,11,"concurrency"),
                          (3,10,"memory"),(4,100,"memory pressure"),(5,1,"memory pressure"),
                          (6,23,"CPU load")]:
            bad = list(end)
            bad[pos] = v
            self.assertIn(why,q.assess([start,bad],26)["holds"])

    def test_reservation(self):
        self.assertEqual(q.margin(88,[2.5]*8,16,4.25),40)
        self.assertLess(q.margin(59,[2.5]*8,16,4.25),q.RESERVE)
        self.assertEqual(q.margin(18,[5]*15,16,4.25),13.75)

    def test_adopted(self):
        with TemporaryDirectory() as d:
            run = Path(d)
            meta = dict(k=0,lo=2,hi=2)
            z = list(range(17))
            expected = {(0,2):dict(label=[1,1],z=z)}
            raw = f"V|512|2|1|1|0|1|2|3|6|{z}\n"
            (run/"values.txt").write_text(raw)
            (run/"log.txt").write_text("in progress")
            with self.assertRaises(AssertionError):
                q.observe_old(run,meta,"test",expected)
            (run/"log.txt").write_text("DONE|55_Y_BATCH\n")
            (run/"values.txt").write_text(raw[:-1])
            with self.assertRaises(AssertionError):
                q.observe_old(run,meta,"test",expected)
            (run/"values.txt").write_text(raw)
            proof = q.observe_old(run,meta,"test",expected)
            self.assertIsNone(proof["exit"])
            self.assertTrue(proof["done"])
            self.assertFalse((run/"verified.json").exists())


class TransitionTests(TestCase):
    def simulate(self,free):
        # Exercise the real admission loop with a synthetic clock and one
        # record per batch. No worker process is started.
        from contextlib import ExitStack
        from types import SimpleNamespace
        state = SimpleNamespace(now=0,closed=0,started=0,high=0)
        jobs = {}
        tasks = [(0,i,i) for i in range(1,109)]
        base = 3855-len(tasks)
        events = []
        def sleep(dt):
            state.now += dt
            self.assertLess(state.now,20000)
        def start(task,stage,source,lock):
            k,i,j = task
            self.assertEqual(task,tasks[state.started])
            state.started += 1
            jobs[i] = state.now+1200
            state.high = max(state.high,len(jobs))
            return SimpleNamespace(pid=i),folder/str(i),dict(k=k,lo=i,hi=j,pid=i)
        def wait4(pid,flags):
            if state.now<jobs[pid]:
                return 0,0,None
            jobs.pop(pid)
            state.closed += 1
            return pid,0,None
        def inventory(*args,**kwargs):
            return list(range(base+state.closed)),[dict(count=base+state.closed-2)]
        def record(path,data):
            events.append((state.now,len(jobs),data))
        with TemporaryDirectory() as tmp, ExitStack() as stack:
            folder = Path(tmp)
            stack.enter_context(patch.object(q,"ROOT",folder))
            stack.enter_context(patch.object(q,"STATE",folder/"state.json"))
            stack.enter_context(patch.object(q,"pressure",return_value=(0,0)))
            stack.enter_context(patch.object(q,"time",SimpleNamespace(sleep=sleep,monotonic=lambda:state.now)))
            stack.enter_context(patch.object(q.os,"wait4",side_effect=wait4))
            stack.enter_context(patch.object(q.os,"getloadavg",return_value=(14,14,14)))
            stack.enter_context(patch("builtins.print"))
            for attr,func in dict(memory=lambda:free,rss=lambda pid:2.5,start=start,
                    inventory=inventory,check_files=lambda:"src",save_once=record,
                    finish=lambda *args:dict(rss_kib=3900000),assemble=lambda *args:None).items():
                stack.enter_context(patch.object(c,attr,func))
            q.supervise(list(range(base)),[],tasks,None,"src","digest",None,26)
            self.assertTrue(json.loads(q.STATE.read_text())["complete"])
        self.assertEqual(state.closed,len(tasks))
        return state.high,events

    def test_automatic_increase(self):
        peak,events = self.simulate(88)
        self.assertEqual(peak,16)
        (when,count,event), = events
        self.assertGreaterEqual(when,7200+11*q.STAGGER)
        self.assertEqual(count,12)
        self.assertEqual(event["metrics"]["holds"],[])

    def test_stays_at_twelve_if_memory_tight(self):
        peak,events = self.simulate(44)
        self.assertEqual(peak,12)
        self.assertEqual(events,[])
