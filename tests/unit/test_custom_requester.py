import requests
import pytest
from custom_requester.custom_requester import CustomRequester

@pytest.fixture
def requester():
    session = requests.Session()
    return CustomRequester(session, base_url="https://fake.test")

def test_send_request_serializes_pydantic_model(requester, mocker, test_user):
    fake_response = mocker.MagicMock(status_code=200, ok=True, text="{}")
    mock_request = mocker.patch.object(requester.session, "request", return_value=fake_response)
    requester.send_request("POST", "/register", data=test_user)
    sent_json = mock_request.call_args.kwargs["json"]
    assert isinstance(sent_json, dict)
    assert sent_json["email"] == test_user.email

@pytest.mark.parametrize("actual_status, expected_status", [
    (400, 200),
    (401, 200),
    (404, 200),
    (500, 200),
    (200, 201),
])
def test_status_error(requester, mocker, actual_status, expected_status):
    fake_response = mocker.MagicMock(status_code=actual_status, ok=False, text="Internal Server Error")
    mocker.patch.object(requester.session, "request", return_value=fake_response)

    with pytest.raises(ValueError, match=str(actual_status)):
        requester.send_request("GET", "/movies", expected_status=expected_status)
