# 分析工具运行记录

这次使用的原始代码是实验三的 `Lab_3/code`（Git 提交 `e510ca431b161217494f9caedb206e83aa4710da`）。另外复制一份项目，用 `inject_defects.py` 加入了下面三个错误，看看各个工具能不能检查出来。

| 编号 | 植入位置 | 错误 |
| --- | --- | --- |
| I01 | `campus_events/event_input.py:133` | 文本校验引用未定义名称 |
| I02 | `campus_events/event_input.py:144` | 容量和票价的整数校验通过后把值加一 |
| I03 | `campus_events/rosters.py:55` | 非发布场次的剩余可用名额从 0 变为 1 |

下面是实验中用到的命令。两份代码都在各自的项目目录下运行，`/path/to/analyze` 换成实际的 `analyze` 目录路径。

```sh
python -m pip install 'pylint==4.2.0' 'crosshair-tool==0.0.118'
python -m pip install -r requirements.txt
python -B -m pylint --disable=all --enable=E,W --reports=n --score=n \
  --persistent=n --output-format=json2 campus_events
PYTHONPATH="$PWD" crosshair check --analysis_kind=PEP316 --report_all \
  /path/to/analyze/CrossHair/contracts.py
```

需要重新生成带错误的代码时，先复制一份原始项目，再运行 `python /path/to/analyze/inject_defects.py /path/to/injected-project`。

每个工具的文件夹里都有真报告和误报的 JSON。Pylint 还保存了原始扫描结果，CrossHair 保存了三条契约的运行结果，ChatGPT 文件夹里可以查看 Codex 分析时使用的提示词。报告中的误报率按实际核查的条目计算，CrossHair 找到的两个反例都属于 I02。
