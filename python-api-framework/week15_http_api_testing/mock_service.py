"""An in-memory user API for testing. Provided: do not edit.

    transport = make_transport()
    client = httpx.Client(transport=transport, base_url="http://mock.test")

Every request needs the header "Authorization: Bearer test-token".
Two extra paths simulate trouble: /slow times out and /broken returns 500.
"""

import json

import httpx

TOKEN = "test-token"


def make_transport():
    """Return a transport with its own fresh set of users."""
    users = {1: {"id": 1, "name": "Asha"}, 2: {"id": 2, "name": "Ben"}}

    def handle(request):
        path, method = request.url.path, request.method
        if path == "/slow":
            raise httpx.ReadTimeout("too slow", request=request)
        if path == "/broken":
            return httpx.Response(500, json={"error": "internal error"})
        if request.headers.get("authorization") != f"Bearer {TOKEN}":
            return httpx.Response(401, json={"error": "missing or invalid token"})
        if path == "/users" and method == "GET":
            limit = int(request.url.params.get("limit", 10))
            return httpx.Response(200, json=list(users.values())[:limit])
        if path == "/users" and method == "POST":
            name = json.loads(request.content).get("name")
            if not name:
                return httpx.Response(422, json={"error": "name is required"})
            user = {"id": max(users, default=0) + 1, "name": name}
            users[user["id"]] = user
            return httpx.Response(201, json=user, headers={"Location": f"/users/{user['id']}"})
        user_id = path.removeprefix("/users/")
        if not user_id.isdigit() or int(user_id) not in users:
            return httpx.Response(404, json={"error": "user not found"})
        if method == "PUT":
            users[int(user_id)]["name"] = json.loads(request.content)["name"]
        if method == "DELETE":
            del users[int(user_id)]
            return httpx.Response(204)
        return httpx.Response(200, json=users[int(user_id)])

    return httpx.MockTransport(handle)
