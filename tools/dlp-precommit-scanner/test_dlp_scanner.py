from dlp_scanner import scan_text


def test_clean_text_passes() -> None:
    assert scan_text("hello cloud secops") == []

def test_detects_key_prefix() -> None:
    assert "aws_access_key" in scan_text("token=" + "AKIA" + "0123456789ABCDEF")
