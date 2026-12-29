# 需求分析

[查看全部 27 条需求](requirements.md)

每条需求列出了来源、优先级、确认状态、前置条件和异常情况。按下面三个问题可以从需求追到后续实现。

| 问题 | 需求 | 后续验证 |
| --- | --- | --- |
| 两个人同时抢最后一个名额，谁能拿到票？ | [并发名额分配](requirements.md#req-014-并发名额分配) | [报名事务与并发测试](../Lab_4/project/tests/test_registrations.py) |
| 已经报满的场次有人取消，候补者会怎样？ | [候补自动递补](requirements.md#req-017-候补自动递补) | [报名与取消](../Lab_4/project/campus_events/registrations.py) |
| 重复扫描同一张票，会生成两次签到吗？ | [扫码检票签到](requirements.md#req-024-扫码检票签到) | [电子票测试](../Lab_4/project/tests/test_tickets.py) |

需求中的访谈编号对应原始访谈记录，原始记录仅在本地留存。未确认的规则见需求清单中的确认状态。

[下一步：界面与 UML 设计 →](../Lab_2/)
