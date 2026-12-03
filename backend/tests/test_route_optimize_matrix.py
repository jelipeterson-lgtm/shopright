"""/route/optimize with many stores: HERE in batches, and a plan even when no routing service answers."""
import pytest

from routers import route as r


class Resp:
    def __init__(self, status, data=None, text=""):
        self.status_code = status
        self._data = data
        self.text = text

    def json(self):
        return self._data


class FakeOutbound:
    """HERE answers with minutes = 10 * (origin index + 1); refuses more than 15 origins like the real API."""

    def __init__(self, here_ok=True, ors_status=410):
        self.here_ok = here_ok
        self.ors_status = ors_status
        self.here_batches = []
        self.ors_calls = 0

    def post(self, url, **kwargs):
        if "hereapi" in url:
            body = kwargs["json"]
            origins, dests = body["origins"], body["destinations"]
            self.here_batches.append(len(origins))
            if not self.here_ok or len(origins) > 15:
                return Resp(400, text="too many origins")
            times = [60 * (i + 1) for i in range(len(origins)) for _ in dests]
            return Resp(200, {"matrix": {"travelTimes": times, "distances": [1609.34] * len(times)}})
        self.ors_calls += 1
        return Resp(self.ors_status, text='<html><title>Deprecated HeiGIT API URL</title></html>')


class Query:
    def __getattr__(self, name):
        return lambda *a, **k: self

    def execute(self):
        return type("Res", (), {"data": []})()


def stores(n):
    return [
        {"retailer_name": "Costco", "store_number": str(i), "program": "RTL-ATT-EDM",
         "latitude": 45.5 + i * 0.01, "longitude": -122.6 - i * 0.01}
        for i in range(n)
    ]


@pytest.fixture
def setup(monkeypatch):
    monkeypatch.setenv("HERE_API_KEY", "here")
    monkeypatch.setenv("OPENROUTESERVICE_API_KEY", "ors")
    monkeypatch.setattr(r, "get_user_id", lambda auth: "user-1")
    monkeypatch.setattr(r, "supabase_admin", type("SB", (), {"table": lambda self, name: Query()})())
    monkeypatch.setattr(r, "geocode", lambda address: (45.52, -122.78))

    def run(fake, n=17):
        monkeypatch.setattr(r, "outbound", fake)
        body = r.OptimizeRequest(stores=stores(n), start_address="6720 NE 84th St, Vancouver, WA",
                                 end_address="9515 NW Leahy Road, Portland, OR 97229", start_time="10:00")
        return r.optimize_route(body, authorization="Bearer x")
    return run


def test_seventeen_stores_go_to_here_in_batches(setup):
    fake = FakeOutbound()
    res = setup(fake)
    assert res["success"], res["error"]
    assert fake.here_batches == [15, 3]  # start + 17 stores = 18 origins
    assert fake.ors_calls == 0
    assert len(res["data"]["route"]) == 17


def test_both_services_down_still_plans_the_route(setup):
    fake = FakeOutbound(here_ok=False, ors_status=410)
    res = setup(fake)
    assert res["success"], res["error"]
    assert fake.ors_calls == 1
    assert len(res["data"]["route"]) == 17
    assert "Deprecated" not in str(res)


def test_small_day_is_one_here_request(setup):
    fake = FakeOutbound()
    res = setup(fake, n=5)
    assert res["success"]
    assert fake.here_batches == [6]
