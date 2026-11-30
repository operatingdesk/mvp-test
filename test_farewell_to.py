import hello


def test_farewell_to_says_goodbye_by_name():
    assert getattr(hello, "farewell_to", None) is not None, "farewell_to() is missing"
    assert hello.farewell_to("Ada") == "goodbye, Ada"
