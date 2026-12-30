from tss import october
from tss.raw import FREEZE


def test_the_methods_havent_changed_since_they_were_frozen():
    assert not FREEZE.exists() or october.unchanged()


def test_the_fingerprint_covers_the_rules():
    names = {p.name for p in (october.ROOT / "sql").glob("*score/*.sql")}
    assert {"percentiles.sql", "unsafe_driving.sql", "flags.sql"} <= names
    assert len(october.fingerprint()) == 64
