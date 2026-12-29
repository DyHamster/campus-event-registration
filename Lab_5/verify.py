"""在一次性 Docker 空卷上测试，记录脱敏 HTTP 结果。"""
import concurrent.futures
import http.client
import json
import os
import secrets
import subprocess
import time
from pathlib import Path

image = os.getenv("LAB5_IMAGE", "campus-lab5:local")
name = "lab5-test-" + secrets.token_hex(5)
secret = secrets.token_urlsafe(32)
admin = dict(username="course_admin", password=secrets.token_urlsafe())
member = dict(username="lab_member", password=secrets.token_urlsafe())
records = []


def docker(*args):
    return subprocess.check_output(
        ["docker", *args], text=True, env=dict(os.environ, COURSE_BOOTSTRAP_TOKEN=secret)
    ).strip()


def request(method, path, expected, body=None, token=None, error=None, media="application/json"):
    headers = {"Content-Type": media}
    if token:
        headers["Authorization"] = "Bearer " + token
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=12)
    raw = json.dumps(body).encode() if isinstance(body, dict) else body
    try:
        conn.request(method, "/v1/" + path, raw, headers)
        response = conn.getresponse()
        payload = response.read()
        data = json.loads(payload) if payload else {}
        if expected == 204:
            assert not payload
        if response.status == 401:
            challenge = response.getheader("WWW-Authenticate")
            assert challenge and (data["code"] == "INVALID_CREDENTIALS" or challenge == "Bearer")
        if response.status >= 400:
            assert data.keys() == {"code", "message"} and data["message"]
        if payload:
            assert response.getheader("Content-Type").split(";")[0] == "application/json"
        assert response.status in (expected if isinstance(expected, tuple) else [expected]), (
            method, path, response.status, data.get("code"), expected)
        if error:
            assert data["code"] == error
        if isinstance(expected, int):
            detail = data.get("code", "")
            if "initialized" in data:
                detail = "initialized=" + str(data["initialized"]).lower()
            elif "role" in data or "user" in data:
                info = data.get("user", data)
                detail = f'{info["id"]} {info["username"]} {info["displayName"]} {info["role"]} {info["status"]}'
            elif "id" in data:
                detail = f'id={data["id"]}'
                if "value" in data:
                    detail += f' value={data["value"]}'
            if isinstance(body, dict) and "value" in body:
                path += "  value=" + str(body["value"])
            records.append(f"{method:6} /v1/{path:<31} {expected}   {response.status}  {detail}")
        return response.status, data
    finally:
        conn.close()


def login(user):
    return request("POST", "auth/login", 200, user)[1]


def race(path, body, token=None):
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        results = list(pool.map(lambda _: request("POST", path, (201, 409), body, token), range(2)))
    assert sorted(r[0] for r in results) == [201, 409]
    records.append(f"POST   /v1/{path + ' x2':<31} 201   201  并发创建成功")
    records.append(f"POST   /v1/{path + ' x2':<31} 409   409  {next(d['code'] for c,d in results if c == 409)}")
    return next(data for code, data in results if code == 201)


def extra_checks(a, path, state, participant, first):
    """单独核对多重错误、账号边界、权限变化以及写失败的原子性。"""
    request("PATCH", "item", 401, {"value":1}, error="UNAUTHENTICATED")
    request("POST", "auth/logout", 401, token=participant, error="UNAUTHENTICATED")
    request("POST", "auth/login", 401, dict(member, username="unknown_user"), error="INVALID_CREDENTIALS")
    request("GET", "accounts", 401, token=secret, error="UNAUTHENTICATED")
    request("GET", "me", 401, token="invalid", error="UNAUTHENTICATED")
    request("PUT", path, 401, b"{", error="UNAUTHENTICATED")
    request("PUT", path, 403, b"{", login(member)["accessToken"], "FORBIDDEN")
    request("PUT", "accounts/1/access", 403, b"{", a, "FORBIDDEN")
    request("PUT", "accounts/missing/access", 404, state, a, "NOT_FOUND")
    request("PUT", "accounts/bad.id/access", 422, state, a, "INVALID_REQUEST")
    for body in [dict(state, role="buyer"), dict(state, status="pending"), {"status":"active"},
                 dict(state, extra=True), dict(state, role=[])]:
        request("PUT", path, 422, body, a, "INVALID_REQUEST")
    request("PUT", path, 200, dict(state, role="admin"), a)
    elevated = login(member)["accessToken"]
    request("PUT", "accounts/1/access", 403, state, elevated, "FORBIDDEN")
    request("PUT", path, 403, state, elevated, "FORBIDDEN")
    request("PUT", path, 200, state, a)
    request("GET", "me", 401, token=elevated, error="UNAUTHENTICATED")
    reader = login(member)["accessToken"]
    request("PATCH", "item", 403, {"value":1}, reader, "FORBIDDEN")
    for method in ("POST", "PATCH", "DELETE"):
        request(method, "item?bad=1", 401, b"{", error="UNAUTHENTICATED")
        request(method, "item?bad=1", 403, b"{", reader, "FORBIDDEN")
        request(method, "item?bad=1", 422, b"{}", a, "INVALID_REQUEST")
    request("PATCH", "item", 422, {"value": 1}, a, "INVALID_REQUEST")
    request("DELETE", "item", 422, token=a, error="INVALID_REQUEST")
    request("POST", "item", 422, b'{"value":'+b'9'*4800+b'}', a, "INVALID_REQUEST")
    request("POST", "item", 400, b'{"value":0,"extra":{"a":1,"a":2}}', a, "INVALID_JSON")
    request("POST", "item", 415, b"{}", a, "UNSUPPORTED_MEDIA_TYPE", "application/json; charset=gbk")
    request("POST", "item", 422, {"value":1, "extra":1}, a, "INVALID_REQUEST")
    request("POST", "item", 422, b'{"value":0.0000000000000000001}', a, "INVALID_REQUEST")
    request("POST", "item", 422, b'{"value":1000000.00000000000001}', a, "INVALID_REQUEST")
    before = request("GET", "item", 200, token=reader)[1]["items"]
    assert {int(row["value"]) for row in before} == {1200, 1000000} and len(before) == 2
    assert request("GET", first, 200, token=reader)[1]["value"] == 1200
    for suffix in ("&id=2","&x=2"):
        request("DELETE", first+suffix, 422, token=a, error="INVALID_REQUEST")
    request("PATCH", first, 422, {"value":False}, a)
    request("PATCH", first, 400, b'{"value":100,"value":200}', a, "INVALID_JSON")
    request("GET", "item?id=01", 404, token=reader, error="NOT_FOUND")
    assert request("GET", "item", 200, token=reader)[1]["items"] == before
    request("POST", "accounts", 400, b'{"username":"test","user\\u006eame":"x"}', error="INVALID_JSON")
    for fields in [dict(username="ab"),dict(username="a"*33),dict(username="1test"),
                   dict(password="a"*7),dict(password="a"*129),dict(displayName=None),
                   dict(displayName="A"*81),dict(displayName="bob\x7f"),dict(status="active")]:
        request("POST", "accounts", 422, dict(member, **fields), error="INVALID_REQUEST")
    for i in range(7):
        u = dict(username=f"sec{i}", password=secrets.token_urlsafe())
        request("POST", "accounts", 201, u)
    edge = dict(username="x"+"y"*31, password="🪴"*125+secrets.token_hex(1)+" ")
    display = " 学" + "🎟"*78
    created = request("POST", "accounts", 201, dict(edge, displayName=display))[1]
    assert created["displayName"] == display
    assert login(edge)["user"] == created
    request("POST", "auth/login", 401, dict(edge, password=edge["password"].strip()),
            error="INVALID_CREDENTIALS")
    request("POST", "auth/login", 422, dict(member, remember=True))
    accounts = request("GET", "accounts", 200, token=a)[1]["items"]
    ids = [row["id"] for row in accounts]
    assert len(ids) >= 11 and ids == sorted(set(ids))
    assert all(row.keys() == {"id","username","displayName","role","status"} for row in accounts)
    request("PUT", path, 200, dict(state, status="disabled"), a)
    disabled = request("GET", "accounts", 200, token=a)[1]["items"]
    assert any(row["username"] == member["username"] and row["status"] == "disabled" for row in disabled)
    request("GET", "me", 401, token=reader, error="UNAUTHENTICATED")
    request("PUT", path, 200, state, a)
    assert request("GET", "me", 200, token=a)[1]["username"] == admin["username"]
    return before, created, edge


def check_rebuild(old, before, created, edge, deleted):
    """用相同的匿名卷和新的服务实例核对状态。"""
    global port
    docker("stop", "-t", "2", old)
    new = docker("run", "--pull=never", "--platform", "linux/amd64", "-d",
                 "--volumes-from", old, "-p", "127.0.0.1::8080", "-e", "COURSE_BOOTSTRAP_TOKEN", image)
    try:
        port = int(docker("port", new, "8080/tcp").split(":")[-1])
        wait_ready()
        assert request("GET", "ready", 200)[1]["initialized"]
        request("POST", "bootstrap", 409, admin, secret, "ALREADY_INITIALIZED")
        assert login(edge)["user"] == created
        token = login(admin)["accessToken"]
        after = request("GET", "item", 200, token=token)[1]["items"]
        assert sorted(after, key=lambda row: row["id"]) == sorted(before, key=lambda row: row["id"])
        request("GET", deleted, 404, token=token, error="NOT_FOUND")
        new_id = request("POST", "item", 201, {"value":0}, token)[1]["id"]
        assert new_id not in {r["id"] for r in before} | {deleted.split("=")[1]}
    finally:
        docker("rm", "-f", new)


def wait_ready():
    for attempt in range(50):
        try:
            request("GET", "ready", (200,))
            return
        except (ConnectionError, http.client.RemoteDisconnected):
            if attempt == 49:
                raise
            time.sleep(.1)


def test():
    ready = request("GET", "ready", 200)[1]
    assert ready == {"ready": True, "initialized": False, "contract":"common-v1", "project":"events"}
    runtime.extend([f"$ curl -s http://127.0.0.1:{port}/v1/ready", json.dumps(ready)])
    request("POST", "accounts", 409, member, error="NOT_INITIALIZED")
    request("POST", "bootstrap", 401, b"{", error="UNAUTHENTICATED")
    root = race("bootstrap", admin, secret)
    records[-2] += "  " + " ".join(root[k] for k in ("id","username","displayName","role","status"))
    request("POST", "bootstrap", 409, admin, secret, "ALREADY_INITIALIZED")
    assert request("GET", "ready", 200)[1]["initialized"]
    session = login(admin)
    a = session["accessToken"]
    assert root == session["user"] == request("GET", "me", 200, token=a)[1]
    request("GET", "me", 401, token=secret)
    request("POST", "accounts", 422, dict(member, role="admin"))
    request("POST", "accounts", 422, dict(member, displayName="   "))
    request("POST", "accounts", 422, dict(member, username="BOB"))
    request("POST", "accounts", 201, member)
    request("POST", "accounts", 409, member, error="USERNAME_TAKEN")
    race("accounts", dict(member, username="another"))
    user = login(member)
    t = user["accessToken"]
    assert user["user"]["role"] == "participant"
    request("GET", "accounts", 403, token=t, error="FORBIDDEN")
    request("PATCH", "item", 401, b"{", error="UNAUTHENTICATED")
    request("PATCH", "item", 403, b"{", t, "FORBIDDEN")
    request("POST", "item", 403, {"value": 0}, t)
    for raw in [b'{"value":0,"value":2}', b'{', b'{"value":NaN}', b'\xff']:
        request("POST", "item", 400, raw, a, "INVALID_JSON")
    request("POST", "item", 415, b"{}", a, "UNSUPPORTED_MEDIA_TYPE", "text/plain")
    for bad in [True, None, -1, 1000001, "990", 0.3]:
        request("POST", "item", 422, {"value": bad}, a, "INVALID_REQUEST")
    request("POST", "item", 422, {}, a)
    for path in ["item?id=", "item?id=1&id=1", "item?other=2"]:
        request("GET", path, 422, token=a)
    assert request("GET", "item", 200, token=a)[1]["items"] == []
    first, second = [request("POST", "item", 201, {"value": 990}, a)[1]["id"] for _ in range(2)]
    assert first != second
    one = "item?id=" + first
    two = "item?id=" + second
    request("PATCH", one, 403, {"value": 1200}, t, "FORBIDDEN")
    assert request("GET", one, 200, token=t)[1]["value"] == 990
    request("PATCH", one, 200, {"value": 1200}, a)
    assert request("GET", two, 200, token=t)[1]["value"] == 990
    request("DELETE", two, 403, token=t)
    request("DELETE", two, 204, token=a)
    request("GET", two, 404, token=t, error="NOT_FOUND")
    assert request("GET", "item", 200, token=t)[1]["items"] == [{"id": first, "value": 1200}]
    third = request("POST", "item", 201, {"value": 0}, a)[1]["id"]
    assert third not in (first, second)
    request("PATCH", "item?id="+third, 200, {"value": 1000000.0}, a)
    request("DELETE", two, 404, token=a)
    request("PATCH", two, 404, {"value": 1}, a)
    other = login(member)["accessToken"]
    request("POST", "auth/logout", 204, token=t)
    request("GET", "me", 401, token=t)
    request("GET", "me", 200, token=other)
    path = "accounts/" + user["user"]["id"] + "/access"
    state = dict(role="participant", status="active")
    request("PUT", "accounts/1/access", 403, state, a)
    request("PUT", path, 200, state, a)
    request("GET", "me", 200, token=other)
    request("PUT", path, 200, dict(state, status="disabled"), a)
    request("POST", "auth/login", 401, member, error="INVALID_CREDENTIALS")
    request("POST", "accounts", 409, member)
    request("PUT", path, 200, state, a)
    request("GET", "me", 401, token=other)
    tokens = [login(member)["accessToken"] for _ in range(2)]
    request("PUT", path, 200, dict(state, role="admin"), a)
    for token in tokens:
        request("GET", "me", 401, token=token)
    snapshot = extra_checks(a, path, state, t, one)
    check_rebuild(container, *snapshot, two)
    print(*records, sep="\n")
    print(len(records), "HTTP assertions passed")


if __name__ == "__main__":
    container = docker("run", "--pull=never", "--platform", "linux/amd64", "-d",
                       "--name", name, "-p", "127.0.0.1::8080", "-e", "COURSE_BOOTSTRAP_TOKEN", image)
    try:
        port = int(docker("port", container, "8080/tcp").split(":")[-1])
        print("docker ps", docker("ps", "--filter", "id="+container, "--format",
                                 "{{.Image}} {{.Status}} {{.Ports}}"))
        runtime = [
            f"$ docker image inspect {image} --format '{{{{.Os}}}}/{{{{.Architecture}}}}'",
            docker("image", "inspect", image, "--format", "{{.Os}}/{{.Architecture}}"),
            "$ docker ps --filter id=" + container[:12],
            docker("ps", "--filter", "id="+container, "--format", "{{.Image}}  {{.Status}}  {{.Ports}}"),
            "$ docker inspect --format '{{range .Mounts}}{{.Type}} {{.Destination}}{{end}}' " + name,
            docker("inspect", "--format", "{{range .Mounts}}{{.Type}} {{.Destination}}{{end}}", container),
        ]
        wait_ready()
        test()
        runtime.append(f"{len(records)} HTTP checks passed")
        Path("evidence").mkdir(exist_ok=True)
        Path("evidence/runtime.txt").write_text("\n".join(runtime)+"\n")
        Path("evidence/checks.txt").write_text("\n".join(records)+"\n")
    finally:
        docker("rm", "-fv", container)
