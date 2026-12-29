# 测试说明

实验三原来的 29 个测试在 Python 3.14.3 下全部通过。这次实验主要使用 Python 3.13.5，修复后共通过 50 个测试，其中活动配置校验有 18 个。具体环境和依赖版本见 `environment.txt`。

想重新跑一遍测试的话，先进入 `project/` 目录，再执行下面的命令。

```sh
python -m pip install -r requirements.txt
python -m pip install 'coverage==7.18.0' 'hypothesis==6.177.0'
python -B -m unittest discover -s tests -v
python -m coverage run --branch --include='*/campus_events/event_input.py' \
  -m unittest discover -s tests -p test_event_input.py -v
python -m coverage report -m
python -B -m unittest discover -s tests -k test_waitlist_ticket_checkin_and_roster_export -v
PYTHONPATH="$PWD" python -B ../test/fuzz_event_input.py
PYTHONPATH="$PWD" python -B ../test/fuzz_event_input.py --replay ../test/fuzz/case-non-text-key.json
```

覆盖率报告中 `Cover` 一列同时考虑了语句和分支。模糊测试的两个入口各设置了 600 个生成用例的上限。Hypothesis 最后找到的失败输入是一个含整数键的字典，保存在 `fuzz/case-non-text-key.json` 中。在原始项目副本中执行重放命令（相应调整目录和 `PYTHONPATH`）可以看到原来的异常，修复后的输出为 `EventError`。

集成测试用 Flask 测试客户端和临时 SQLite 数据库模拟报名、候补、出票、签到和导出名单的过程，测试代码在 `project/tests/test_web.py` 里，单独运行的记录见 `integration.txt`。
