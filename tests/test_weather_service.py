import pytest
from unittest.mock import Mock, patch
import requests

import weather_service


def test_get_weather_success():
    """Mock `requests.get` to return dummy JSON data."""
    dummy = {"temp": 20, "condition": "sunny"}
    mock_resp = Mock()
    mock_resp.json.return_value = dummy

    with patch("weather_service.requests.get", return_value=mock_resp) as mock_get:
        result = weather_service.get_weather("lima")
        mock_get.assert_called_once_with("https://api.weather.com/v3/weather/lima")
        assert result == dummy


def test_get_weather_request_exception_propagates():
    """If requests.get raises, the exception should propagate (no handling in function)."""
    with patch("weather_service.requests.get", side_effect=requests.exceptions.RequestException("fail")):
        with pytest.raises(requests.exceptions.RequestException):
            weather_service.get_weather("lima")
