"""实验五公共 HTTP 接口，运行入口为 python -m campus_events.api。"""

import hmac
import json
import os
import re
import sqlite3
from decimal import Decimal, InvalidOperation
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from . import accounts, categories
from .accounts import ApiError, require
from .database import create_schema, open_database


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("重复字段")
    return obj


def invalid_number(value):
    raise ValueError("非法数字")


def bearer(headers):
    fields = headers.get_all("Authorization", [])
    if len(fields) == 1:
        match = re.fullmatch(r"Bearer +([A-Za-z0-9._~-]+)", fields[0], re.I)
        if match:
            return match[1]
    raise ApiError(401, "UNAUTHENTICATED", "缺少有效令牌")


class Handler(BaseHTTPRequestHandler):
    def body(self):
        if self.headers.get_content_type() != "application/json" or (
            self.headers.get_content_charset("utf-8") not in ("utf-8", "utf8")
        ):
            raise ApiError(415, "UNSUPPORTED_MEDIA_TYPE", "请使用 UTF-8 application/json")
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 <= size <= 1048576:
                raise ValueError()
            raw = self.rfile.read(size).decode("utf-8")
            data = json.loads(raw, object_pairs_hook=unique_object, parse_int=Decimal, parse_float=Decimal,
                              parse_constant=invalid_number)
            json.dumps(data, ensure_ascii=False, default=str).encode("utf-8")
        except (ValueError, RecursionError, InvalidOperation):
            raise ApiError(400, "INVALID_JSON", "JSON 无法解析或包含重复字段") from None
        require(isinstance(data, dict))
        return data

    def dispatch(self, db):
        method = self.command
        url = urlsplit(self.path)
        path = url.path
        if method == "GET" and path == "/v1/ready":
            return 200, dict(ready=True, contract="common-v1", project="events",
                             initialized=accounts.initialized(db))

        if method == "POST" and path == "/v1/bootstrap":
            secret = self.server.bootstrap
            if not secret or not hmac.compare_digest(bearer(self.headers).encode(), secret):
                raise ApiError(401, "UNAUTHENTICATED", "初始化令牌无效")
            return 201, accounts.register(db, self.body(), bootstrap=True)
        if method == "POST" and path == "/v1/accounts":
            return 201, accounts.register(db, self.body())
        if method == "POST" and path == "/v1/auth/login":
            return 200, accounts.login(db, self.body())

        token = bearer(self.headers)
        actor = accounts.current(db, token)
        if method == "GET" and path == "/v1/me":
            return 200, actor
        if method == "POST" and path == "/v1/auth/logout":
            db.execute("DELETE FROM sessions WHERE digest=?", (accounts.digest(token),))
            return 204, None
        if path == "/v1/item" and method == "GET":
            return self.item(db, actor, url.query)
        if actor["role"] != "admin":
            raise ApiError(403, "FORBIDDEN", "仅管理员可执行该操作")
        if method == "GET" and path == "/v1/accounts":
            rows = db.execute("SELECT * FROM users ORDER BY CAST(id AS TEXT)")
            return 200, {"items": [accounts.public(row) for row in rows]}
        access = re.fullmatch(r"/v1/accounts/([^/]+)/access", path)
        if method == "PUT" and access:
            target = accounts.access_target(db, actor, unquote(access[1]))
            return 200, accounts.update_access(db, target, self.body())
        if path == "/v1/item" and method in ("POST", "PATCH", "DELETE"):
            return self.item(db, actor, url.query)
        raise ApiError(404, "NOT_FOUND", "接口不存在")

    def item(self, db, actor, query):
        params = parse_qs(query, keep_blank_values=True)
        method = self.command
        item_id = None
        if method == "POST" or (method == "GET" and not query):
            require(not query)
        else:
            require(list(params) == ["id"] and len(params["id"]) == 1)
            item_id = params["id"][0]
            require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", item_id))
        value = None
        if method in ("POST", "PATCH"):
            body = self.body()
            require(body.keys() == {"value"})
            number = body["value"]
            require(isinstance(number, Decimal) and 0 <= number <= 1000000
                    and number == int(number))
            value = int(number)
        if method == "POST":
            return 201, {"id": categories.create_item(db, actor["id"], value)}
        result = categories.items(db, method, item_id, value)
        if result is None:
            raise ApiError(404, "NOT_FOUND", "票种不存在")
        return (204, None) if method == "DELETE" else (200, result)

    def handle_api(self):
        try:
            with open_database(self.server.database) as db:
                # Serialize mutations before checking permissions to avoid stale sessions.
                db.execute("BEGIN" if self.command == "GET" else "BEGIN IMMEDIATE")
                status, result = self.dispatch(db)
        except ApiError as error:
            status, result = error.status, {"code": error.code, "message": str(error)}
        except sqlite3.Error:
            status, result = 503, {"code": "NOT_READY", "message": "存储不可用"}
        payload = b"" if status == 204 else json.dumps(result, ensure_ascii=False).encode()
        self.send_response(status)
        if status == 401:
            challenge = "Bearer" if result["code"] == "UNAUTHENTICATED" else "CourseLogin"
            self.send_header("WWW-Authenticate", challenge)
        if status != 204:
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = handle_api


def serve():
    database = Path(os.getenv("COURSE_DATA_DIR", "/data")) / "events.sqlite3"
    with open_database(database, create=True) as db:
        create_schema(db)
        accounts.initialize(db)
    with ThreadingHTTPServer(("0.0.0.0", 8080), Handler) as server:
        server.database = database
        server.bootstrap = os.getenv("COURSE_BOOTSTRAP_TOKEN", "").encode()
        server.serve_forever()


if __name__ == "__main__":
    serve()
