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
| 1 | waynboot-mall | API 自动化 + 四大中间件 / API automation + middleware |
| 2 | juice-shop | UI E2E + 安全测试 / UI E2E + security |
| 3 | mall | 企业级复用 / Enterprise-scale reuse |
| 4 | Open Food Facts | APP 测试 / Mobile app testing |

## 技术栈 / Tech Stack

Python 3.12+ · Pytest · Requests (API) · Playwright (UI) · Locust · Faker · Allure · uv

## 当前阶段 / Current Stage

阶段 0+1 — simplebank + waynboot-mall 并行推进。
Stage 0+1 — simplebank + waynboot-mall, building API automation in parallel.
