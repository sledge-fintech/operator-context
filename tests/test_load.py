def test_known():
    from context.load import known
    assert "operator" in known()
