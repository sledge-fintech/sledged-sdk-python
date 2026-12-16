def test_init():
    from sledged.client import Client
    assert Client("http://x").base_url == "http://x"
