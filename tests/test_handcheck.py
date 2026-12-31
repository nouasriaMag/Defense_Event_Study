import pandas as pd

from contract_surprise.handcheck import sample


def test_rounds_never_repeat_rows():
    df = pd.DataFrame({"x": range(500)})
    rounds = [set(sample(df, n).x) for n in (1, 2, 3)]
    assert all(len(r) == 30 for r in rounds)
    assert len(set.union(*rounds)) == 90
