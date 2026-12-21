import httpx
import pytest

from week15_http_api_testing.api_client import ApiClient, ApiError, ApiUnavailable
from week15_http_api_testing.exercises import clean_params, should_retry, status_family
from week15_http_api_testing.mock_service import TOKEN, make_transport


@pytest.mark.parametrize("status, expected", [
    (200, "success"), (299, "success"), (301, "redirect"), (404, "client error"),
    (500, "server error"), (100, "other"), (600, "other"),
])
def test_status_family(status, expected):
    assert status_family(status) == expected


@pytest.mark.parametrize("method, status, expected", [
    ("GET", 503, True), ("put", 429, True), ("POST", 503, False), ("GET", 404, False), ("GET", 500, False),
])
def test_should_retry(method, status, expected):
    assert should_retry(method, status) is expected


def test_clean_params():
    params = {"q": "a", "page": None, "active": True, "offset": 0}
    assert clean_params(params) == {"q": "a", "active": "true", "offset": 0}
    assert params["page"] is None


@pytest.fixture
def api():
    return ApiClient("http://mock.test", TOKEN, transport=make_transport())


def test_list_users(api):
    assert [user["name"] for user in api.list_users()] == ["Asha", "Ben"]
    assert len(api.list_users(limit=1)) == 1


def test_create_rename_and_delete(api):
    user = api.create_user("Chen")
    assert api.get_user(user["id"]) == {"id": 3, "name": "Chen"}
    assert api.rename_user(3, "Chen Li")["name"] == "Chen Li"
    assert api.delete_user(3) is None
    with pytest.raises(ApiError) as caught:
        api.get_user(3)
    assert (caught.value.status, caught.value.message) == (404, "user not found")


def test_invalid_request(api):
    with pytest.raises(ApiError, match="name is required") as caught:
        api.create_user("")
    assert caught.value.status == 422


def test_wrong_token_does_not_leak():
    api = ApiClient("http://mock.test", "wrong-token", transport=make_transport())
    with pytest.raises(ApiError) as caught:
        api.list_users()
    assert caught.value.status == 401
    assert "wrong-token" not in str(caught.value)


def test_timeout_is_chained(api):
    with pytest.raises(ApiUnavailable) as caught:
        api.request("GET", "/slow")
    assert isinstance(caught.value.__cause__, httpx.TimeoutException)


def test_connection_error_and_non_json_error():
    def refuse(request):
        raise httpx.ConnectError("refused", request=request)

    with pytest.raises(ApiUnavailable):
        ApiClient("http://mock.test", "t", transport=httpx.MockTransport(refuse)).list_users()
    gateway = httpx.MockTransport(lambda request: httpx.Response(502, text="Bad gateway"))
    with pytest.raises(ApiError, match="Bad gateway"):
        ApiClient("http://mock.test", "t", transport=gateway).list_users()
