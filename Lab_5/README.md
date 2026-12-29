# 票种与账号 HTTP API

[接口实现](code/campus_events/api.py) · [账号管理](code/campus_events/accounts.py) · [票种存储](code/campus_events/categories.py) · [容器配置](code/Dockerfile) · [自测脚本](verify.py)

实验五从前一版系统中取出账号和报名类别，按课程的 `common-v1` 约定提供 13 项操作。每条 `item` 对应一个场次下的票种，`value` 以分为单位，990 表示 9.90 元。管理员可以新增、改价和删除，普通参与者只能查询。

## 先跑一次自测

在仓库根目录执行，需有 Python 3.11+、Docker 和本地可用的 `linux/amd64` 版 `python:3.12-slim` 基础镜像。服务只使用 Python 标准库。

```sh
cd Lab_5
docker build --platform linux/amd64 --pull=false --network=none -t campus-lab5:local code
python3 verify.py
```

脚本创建临时空卷，测试并发初始化、重复注册、权限和令牌失效、票价边界以及同一数据卷上的容器重建。结束时清理测试容器和卷，结果写到本地 `evidence/checks.txt`。已有镜像可用 `LAB5_IMAGE=镜像名 python3 verify.py` 指定。

## 手动调用

在 `Lab_5` 目录执行。第一次运行使用一个新的命名卷，后续使用同一卷可以读回原数据。

```sh
export COURSE_BOOTSTRAP_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
docker run -d --name campus-api -p 127.0.0.1:8080:8080 \
  -e COURSE_BOOTSTRAP_TOKEN --mount source=campus-events-data,target=/data campus-lab5:local
base=http://127.0.0.1:8080/v1
curl --retry 5 --retry-connrefused -sS "$base/ready"
```

空库会显示 `initialized: false`。下面用临时生成的密码创建管理员并登录。初始化令牌仅用于第一次创建管理员，平时访问接口用登录返回的 `accessToken`。

```sh
body="$(python3 -c 'import json,secrets; print(json.dumps(dict(username="local_admin",password=secrets.token_urlsafe())))')"
curl -sS -H "Authorization: Bearer $COURSE_BOOTSTRAP_TOKEN" \
  -H 'Content-Type: application/json' -d "$body" "$base/bootstrap"
token="$(curl -fsS -H 'Content-Type: application/json' -d "$body" "$base/auth/login" \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["accessToken"])')"
curl -i -H "Authorization: Bearer $token" -H 'Content-Type: application/json' \
  -d '{"value":990}' "$base/item"
curl -sS -H "Authorization: Bearer $token" "$base/item"
```

首次新增会创建默认活动和场次。再次提交同一金额得到另一个 ID。用实际返回的 ID 替换下例的 1。

```sh
curl -i -X PATCH -H "Authorization: Bearer $token" -H 'Content-Type: application/json' \
  -d '{"value":1200}' "$base/item?id=1"
curl -sS -H "Authorization: Bearer $token" "$base/item?id=1"
```

在同一终端运行 `docker stop campus-api` 停止，运行 `docker start campus-api` 恢复。示例密码只保存在当前终端的 `body` 变量中。

## 在浏览器中切换角色

[本地演示页](demo/index.html) 通过 [preview.py](demo/preview.py) 转发本机的 API 请求。演示页会自动登录预设的两个账号，所以只绑定回环地址，并使用单独的临时数据库。与上面的手动示例二选一，先确保 8080 和 8085 端口空闲。

```sh
# 在 Lab_5 中运行，先按上文构建镜像。
export COURSE_BOOTSTRAP_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')"
export DEMO_ADMIN="$(python3 -c 'import secrets; print(secrets.token_urlsafe())')"
export DEMO_STUDENT="$(python3 -c 'import secrets; print(secrets.token_urlsafe())')"
docker run --rm -d --name campus-preview -p 127.0.0.1:8080:8080 -p 127.0.0.1:8085:8085 \
  -e COURSE_BOOTSTRAP_TOKEN -e DEMO_ADMIN -e DEMO_STUDENT \
  -v "$PWD/demo:/demo:ro" campus-lab5:local
base=http://127.0.0.1:8080/v1
curl --retry 5 --retry-connrefused -fsS "$base/ready"
curl -fsS -H "Authorization: Bearer $COURSE_BOOTSTRAP_TOKEN" -H 'Content-Type: application/json' \
  -d "{\"username\":\"demo_admin\",\"password\":\"$DEMO_ADMIN\"}" "$base/bootstrap"
curl -fsS -H 'Content-Type: application/json' \
  -d "{\"username\":\"demo_student\",\"password\":\"$DEMO_STUDENT\"}" "$base/accounts"
docker exec -d campus-preview python /demo/preview.py
```

打开 [本机演示页](http://127.0.0.1:8085/)，以管理员身份新增两种 990 分的票。切换到普通用户尝试改价，观察右侧的 403，再切回管理员改价并刷新。运行 `docker stop campus-preview` 会结束这次临时演示并回收匿名卷。

## 接口一览

| 操作 | 方法与路径 | 访问条件 |
| --- | --- | --- |
| 就绪检查 | `GET /v1/ready` | 公开 |
| 创建首位管理员 | `POST /v1/bootstrap` | 空库和初始化令牌 |
| 注册、列出账号 | `POST /v1/accounts`、`GET /v1/accounts` | 注册需已初始化，列出账号需管理员 |
| 登录、退出、查看本人 | `POST /v1/auth/login`、`POST /v1/auth/logout`、`GET /v1/me` | 登录用账号密码，后两项用登录令牌 |
| 更新角色和状态 | `PUT /v1/accounts/{accountId}/access` | 管理员，禁止修改本人或初始管理员 |
| 票种列表、详情 | `GET /v1/item`、`GET /v1/item?id=1` | 已登录 |
| 新增、改价、删除 | `POST /v1/item`、`PATCH /v1/item?id=1`、`DELETE /v1/item?id=1` | 管理员 |

## 测试记录

[空库就绪](evidence/runtime.png) · [初始化与登录](evidence/setup.png) · [普通账号](evidence/member.png) · [修改和删除](evidence/ticket.png) · [异常请求](evidence/errors.png) · [离线公开样例](evidence/judge.png)

两张票价格相同时，只修改其中一张。普通用户提交改价请求收到 403，管理员修改后第一张票为 1200 分，第二张仍为 990 分。管理员删除第二张后，查询已删除的 ID 返回 404。

![票种价格、编号与权限的实测结果](evidence/ticket.png)
