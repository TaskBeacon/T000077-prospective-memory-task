from pathlib import Path
from src.utils import build_plans, pm_order, summarize

ROOT = Path(__file__).resolve().parents[1]

def test_placement_and_parity():
    assert pm_order(101, 77077) == pm_order(102, 77077)[::-1]
    for count, step, first in [(16,4,"FLOWER"),(105,25,"SUMMER")]:
        positions = [step*i for i in range(1,5)]
        plans = build_plans(ROOT, block_type="focal", count=count, target_positions=positions, seed=77077, block_index=1)
        assert plans[0].stimulus == first
        assert [p.index for p in plans if p.pm_target] == positions
        assert all(p.pm_target == (p.stimulus=="PACKET") for p in plans)
        assert sum(p.correct_key=="j" for p in plans) == count//2

def test_lexical_and_intention_independent():
    rows = [{"pm_target":True,"pm_hit":True,"block_type":"focal","ongoing_correct":False}]
    assert summarize(rows)["lexical_accuracy"] == 0
    assert summarize(rows)["focal_pm_accuracy"] == 1
