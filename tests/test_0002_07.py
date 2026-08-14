from src.svc_0002_07 import Rec_0002_07, Proc_0002_07, report_0002_07
def test_total_0002_07():
    assert Rec_0002_07(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0002_07():
    r = Rec_0002_07(2, "b", qty=2, price_cents=500)
    assert Proc_0002_07().discount(r, 10) >= 0
def test_report_0002_07():
    recs = [Rec_0002_07(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0002" in report_0002_07(recs)
