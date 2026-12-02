# 电商客服订单查询与人工接管系统

客服收到查单消息后，需要先确认订单归属，再决定回复内容。这里用离线会话事件演示三种处理结果，分别是返回订单状态、忽略重复消息、查询超时后交给人工。示例返回待执行的动作，方便核对路由逻辑。

## 回放查单消息与人工接管

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/portfolio-support-order-handoff
python order_handoff.py
```

离线回放 5 条消息，本人查单返回已发货，重复投递被忽略，另一联系人查同一单只得到不可用。模拟超时返回转人工，该会话下一条来信被忽略。

## 实现与文档

- [查看核心源码 · order_handoff.py](project-extensions/portfolio-support-order-handoff/order_handoff.py)
- [服务接口](app/controllers) · [客服工作台](app/javascript) · [会话数据模型](db)
- [接口、输入格式与示例](project-extensions/portfolio-support-order-handoff/IMPLEMENTATION.md)

## 开源组件与许可

Chatwoot 提供客服会话与消息接口。此处收录社区版代码。 [Chatwoot 固定版本](https://github.com/chatwoot/chatwoot/tree/b0d70aa345480cf0794245c187e87cc8e50bb7de) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
