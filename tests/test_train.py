def test_imports():
    import config
    import train
    assert hasattr(config, "DATA_DIR")
    assert callable(train.train)
