# qe-framework

> 多靶场自动化测试框架 · A multi-target test automation framework

面向系统化学习 AI 协作自动化测试而建：从 API 自动化起步，逐步演进为可复制的测试平台，最终走向 AI Agent 自主决策测试。

Built for systematically learning AI-collaborative test automation — starting from API automation, growing into a reusable testing platform, and ultimately toward AI-agent-driven autonomous testing.

## 演进路线 / Roadmap

`qe-framework → qe-platform → agentic-qe-platform`

- **阶段 1 / Stage 1**：打基础，建立测试架构能力 / Build the foundation & testing architecture
- **阶段 2 / Stage 2**：多靶场 + CI + 报告，形成可复制平台 / Multi-target + CI + reporting
- **阶段 3 / Stage 3**：AI Agent 自主决策测试 / AI-agent autonomous testing

## 靶场路线 / Target Ranges

| 阶段 Stage | 靶场 Target | 重点 Focus |
|:--:|---|---|
| 0 | simplebank | Go HTTP + gRPC 双协议 API 自动化 / Go dual-protocol API automation |
| 1 | waynboot-mall | API + 中间件 + **Selenium 后台 UI** + 性能（Locust/JMeter）/ API + middleware + Selenium admin UI + performance |
| 2 | juice-shop | **Playwright** UI E2E + 安全测试（去同质化，不重做常规 API）/ Playwright E2E + security, no redundant API |
| 3 | mall | 企业级复用 / Enterprise-scale reuse |
| 4 | Open Food Facts | APP 测试 / Mobile app testing |

## 技术栈 / Tech Stack

Python 3.12+ · Pytest · Requests (API) · Selenium (admin UI) · Playwright (E2E) · Locust · JMeter · Faker · Allure · uv

## 当前阶段 / Current Stage

阶段 0+1 — simplebank + waynboot-mall 并行推进。
Stage 0+1 — simplebank + waynboot-mall, building API automation in parallel.

## 目录结构

<!-- PROJECT_STRUCTURE_START -->
```
qe-framework/
├── docs/
│   └── resume-project.md
├── src/
│   └── qe_framework/
│       ├── core/
│       │   ├── __init__.py
│       │   └── config.py
│       ├── __init__.py
│       └── py.typed
├── tests/
│   └── unit/
│       ├── __init__.py
│       └── test_config.py
├── CLAUDE.md
├── README.md
├── pyproject.toml
├── update_tree.py
└── uv.lock

7 directories, 12 files
```
<!-- PROJECT_STRUCTURE_END -->



#### API test:
[Allure测试报告](https://felixdi.github.io/qe-framework/api-allure-report/)



#### UI test:
[Allure测试报告](https://felixdi.github.io/qe-framework/ui-allure-report/)