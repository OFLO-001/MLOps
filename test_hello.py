from hello import more_hello, bye


def test_more_hello():
    assert more_hello() == "Hello"

def test_more_hello2():
    assert bye() == "BYE"


