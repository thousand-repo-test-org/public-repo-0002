from src.svc_0002_11 import Rec_0002_11, Proc_0002_11, report_0002_11
def test_total_0002_11():
    assert Rec_0002_11(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0002_11():
    r = Rec_0002_11(2, "b", qty=2, price_cents=500)
    assert Proc_0002_11().discount(r, 10) >= 0
def test_report_0002_11():
    recs = [Rec_0002_11(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0002" in report_0002_11(recs)
