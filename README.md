# 电商客服订单查询与人工接管系统

接收 Chatwoot 访客消息，依据客户身份查询订单，输出回复或转人工动作。自动回复与人工接管共用会话标识，便于客服人员在原会话内继续处理异常订单。

## 系统源码

系统采用 [chatwoot](https://github.com/chatwoot/chatwoot/tree/b0d70aa345480cf0794245c187e87cc8e50bb7de) 的源码快照，点击下列目录或文件即可查看实现。

- [服务接口](app/controllers)
- [客服工作台](app/javascript)
- [会话数据模型](db)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `order_handoff.py`](project-extensions/portfolio-support-order-handoff/order_handoff.py)**

[扩展说明、输入样例及运行步骤](project-extensions/portfolio-support-order-handoff/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/portfolio-support-order-handoff`。

本快照收录社区版可再分发目录；企业授权目录另行授权。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

