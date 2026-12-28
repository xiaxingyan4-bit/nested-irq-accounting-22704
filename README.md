# 中断嵌套造成运行时间重复记账

离线教学任务，仅用 Python 标准库。在 CPython 3.8.15 新的可写目录执行 python -I -B run_all.py。三个独立进程分别运行本地起始版、同会话试做版和参考版，重建 reports/ 下的报告。单独运行试做版可执行 python -I -B tests/verify.py trial。勿用 -O 关闭断言。起始版预期退出 1，其余两版退出 0，全部符合预期时总入口退出 0。

交给答题者 instruction.md、rubric.md 和 environment/，其余供评测方保留。本地评测已审查的候选代码时，复制整个目录到临时目录，只替换 trial/output/ 下两个文件，单跑 trial。子进程没有安全隔离能力，勿直接运行未知外来代码。environment/Dockerfile 仅用于描述起始环境，未构建或实测 Docker、Harbor CLI。主要入口使用标准 Python。

自动得分上限 80，人工项尚未判定。试做和出题来自同一会话，详见 trial/provenance.md。

## 复测路线

1. 在干净的可写目录中保留仓库结构，运行 python -I -B run_all.py。按 rubric.md 与 REVIEW.md 核对三版分项，不要将自动分视为人工验收结果。
2. 执行 python -I -B example_22704.py，复核首例和 286 组切点。
3. 执行 python -I -B audit.py，复核 1001 组嵌套、66 组双向迁移和一次深栈压力测试。检查用闭式区间长度计算结果，并分别保留和删除所有 Q 操作核对终态。补充检查不重复计分。
4. 运行命令与原始标准输出见 reports/replay.txt。相同 Python 版本下可比较 JSON 报告。SHA256SUMS.json 覆盖清单自身以外的交付文件，按仓库 LF 字节计算。

目录结构和步骤只面向已审阅的本地模拟代码。题目、试做、参考答案和测试都在本仓库中，进行测评时只把题面、评分细则和起始环境发给答题者。
