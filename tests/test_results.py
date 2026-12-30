import pytest

from tss import results


def test_halves_round_like_a_browser():
    assert results.percent(0.1225) == "12.3%"
    assert results.number(2.675) == "2.68"
    assert results.whole(1234567) == "1,234,567"


def test_a_name_is_used_once_and_belongs_to_a_group():
    r = results.Registry()
    r.add("main.share", 0.5, "50.0%")
    with pytest.raises(KeyError):
        r.add("main.share", 0.6, "60.0%")
    with pytest.raises(KeyError):
        r.add("nowhere.share", 0.6, "60.0%")


def test_a_number_nobody_registered_is_found():
    rows = {"a": {"text": "36.8%"}, "b": {"text": "34.9% to 38.5%"}, "c": {"text": "1,234"}}
    page = '<p>The share was 36.8% (34.9 to 38.5) of 1,234.</p><script>var x = 99</script>'
    assert results.unknown_numbers(page, rows, html=True) == []
    assert results.unknown_numbers(page.replace("36.8", "37.8"), rows, html=True) == ["37.8"]
    assert results.unknown_numbers('<img alt="It rose to 51.8%">', rows, html=True) == ["51.8"]
