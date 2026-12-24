from workspace_audit.config import load_config
from workspace_audit.summary import summarize


def test_defaults():
    assert load_config() == {"name": "workspace", "enabled": True, "workers": 2}


def test_normalization():
    config = load_config({"name": " demo ", "enabled": "no", "workers": "4"})
    assert config == {"name": "demo", "enabled": False, "workers": 4}
    assert summarize(config) == "demo: disabled with 4 worker(s)"
