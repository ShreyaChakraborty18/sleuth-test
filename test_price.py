from price import parse_price


def test_reads_a_price_with_cents() -> None:
    assert parse_price("4.50") == 4.5
