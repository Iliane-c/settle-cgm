import pytest

from settle.config import DATA
from settle.direct import load_direct


@pytest.mark.skipif(not (DATA / "direct").exists(), reason="data not downloaded")
def test_averages_match_table_1_of_the_article():
    p = load_direct()
    stayed, relapsed = p[~p.relapsed], p[p.relapsed]
    assert (len(stayed), len(relapsed)) == (20, 13)
    assert round(stayed.weight_24.mean(), 1) == 88.8 and round(relapsed.weight_24.mean(), 1) == 95.9
    assert round((relapsed.weight_24 - relapsed.weight_5).mean(), 1) == 11.3
    assert round((stayed.weight_24 - stayed.weight_5).mean(), 1) == 6.6      # only true if visits are linked well
