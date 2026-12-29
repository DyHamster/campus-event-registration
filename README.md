# 校园活动票务与报名系统

[网页使用说明](Lab_4/project/README.md) · [HTTP API](Lab_5/README.md) · [测试与修复](Lab_4/README.md)

举办方创建活动并设置场次、票价和名额，管理员审核后开放报名。参与者可以领取电子票，满员时可以选择候补。有人取消报名后，系统会把名额分给队首符合条件的参与者，并作废原票。检票员可以扫描二维码签到。

![实验四的本地演示页面：活动查询、分类、时间和剩余名额](Lab_4/web-demo.png)

## 在本机试一次报名

完整网页和命令行保存在实验四。需要 Python 3.10+ 和 Make，以下命令从仓库根目录运行。

```sh
cd Lab_4/project
make setup
make demo
```

打开 [活动广场](http://127.0.0.1:8000/)，用演示账号 `student` 登录，密码为 `campus-demo`。选择有余位的场次报名，再到「我的活动」打开电子票。切换到 `organizer` 可查看报名名单。按 Ctrl+C 退出，数据保存在本机的 `data/` 下。

要体验管理员改价和普通用户的权限差异，见[实验五的 Docker 运行说明](Lab_5/README.md)。该服务使用独立数据库，默认监听 8080 端口。

## 五次实验

| 阶段 | 做了什么 | 从哪里看 |
| --- | --- | --- |
| [01 · 需求分析](Lab_1/) | 从访谈整理出 27 条需求，记录来源、优先级与待确认规则 | [需求清单](Lab_1/requirements.md) |
| [02 · 系统设计](Lab_2/) | 设计报名流程、并发名额分配与四类角色的页面 | [UML](Lab_2/UML/) · [界面原型](Lab_2/UI界面/) |
| [03 · 软件实现](Lab_3/) | 用 Python、Flask 和 SQLite 实现网页、命令行与电子票 | [运行说明](Lab_3/code/README.md) · [实现记录](Lab_3/README.md) |
| [04 · 分析与测试](Lab_4/) | 用分析工具和回归用例定位并修复三个缺陷 | [修复后的项目](Lab_4/project/) · [测试说明](Lab_4/test/) |
| [05 · API 与容器化](Lab_5/) | 将账号、权限和票种操作开放为 HTTP 接口，用数据卷保留状态 | [接口说明](Lab_5/README.md) · [Dockerfile](Lab_5/code/Dockerfile) · [本地自测](Lab_5/verify.py) |

各阶段保留当时的目录结构，方便将设计、实现和后续修复对应起来。例如，追踪「多人争抢最后一个名额」可以依次阅读[并发需求](Lab_1/requirements.md#req-014-并发名额分配)、[时序图](Lab_3/UML/04-UML时序图-并发最后名额.png)和[报名事务](Lab_4/project/campus_events/registrations.py)。

## 运行测试

[GitHub Actions](.github/workflows/ci.yml) 支持在 Actions 页面手动运行实验三、四的单元测试和实验五的容器自测。

实验三和四各有独立的虚拟环境。首次进入对应项目时先执行 `make setup`，再运行 `make test`。实验五通过 Docker 在临时数据卷中检查服务，包含容器重建和读回。

```sh
make -C Lab_3/code test
make -C Lab_4/project test
cd Lab_5
docker build --platform linux/amd64 -t campus-lab5:local code
python3 verify.py
```
