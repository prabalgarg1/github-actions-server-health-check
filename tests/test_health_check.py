import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

from health_check import check_url


def test_successful_url():
    with patch("health_check.urllib.request.urlopen") as mock_url:
        mock_url.return_value.__enter__.return_value.status = 200
        assert check_url("https://example.com")


def test_failed_url():
    with patch("health_check.urllib.request.urlopen", side_effect=Exception("Connection error")):
        assert not check_url("https://example.com")
