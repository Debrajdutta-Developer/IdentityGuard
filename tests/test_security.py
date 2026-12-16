def test_authenticate_valid_key(monkeypatch):
    monkeypatch.setenv("IDENTITYGUARD_API_KEYS", "test-key:admin")
    import app.security as security
    security.API_KEYS = {"test-key": "admin"}
    assert security.authenticate("test-key") == "admin"


def test_authenticate_invalid_key(monkeypatch):
    import app.security as security
    security.API_KEYS = {"test-key": "admin"}
    assert security.authenticate("wrong-key") is None


def test_no_predictable_default_api_key(monkeypatch):
    import importlib
    import app.security as security

    monkeypatch.delenv("IDENTITYGUARD_API_KEYS", raising=False)
    importlib.reload(security)
    assert security.API_KEYS == {}
    assert security.authenticate("dev-key") is None
