# qe-framework — 多靶场自动化测试架构

## 项目定位

- **当前**：多靶场自动化测试框架（Python 库，`uv init --lib`）
- **演进路线**：qe-framework → qe-platform → agentic-qe-platform
  - 阶段 1：打基础，建立测试架构能力（simplebank + waynboot-mall 双靶场并行）
  - 阶段 2：多靶场 + CI + 报告 + 可复制的平台（juice-shop 补上安全测试）
  - 阶段 3：AI Agent 自主决策测试（agent/ 成为核心）
- GitHub 仓库名可在 Settings 里随时改，URL 自动重定向

## 学习路径（靶场顺序）



simplebank  →  waynboot-mall  →  juice-shop  →  mall  →  Open Food Facts  →  测试智能体
(Go 银行)       (后端深度)       (前端+安全)    (企业级)    (APP 测试)              (agent)



| 阶段 | 靶场 | 技术栈 | 重点学习 |
|:--:|------|------|------|
| 0 | simplebank | Go + PostgreSQL + Redis | Gin + gRPC 双协议 API 自动化，JWT/PASETO 认证 |
| 1 | waynboot-mall | Spring Boot / MySQL / Redis / ES / RabbitMQ | API 自动化 + 数据库验证 + 中间件测试 + **Selenium**（admin 后台 UI，老项目练手）+ 性能双轨（Locust 打底 + JMeter 补简历标签） |
| 2 | juice-shop | Node.js / SQLite / PostgreSQL | **Playwright** 复杂 UI E2E + 安全测试（越权、注入、Token）——**去同质化**，不做常规业务 API 自动化 |
| 3 | mall | Spring Boot（重型） | 企业级电商，数十万行代码，验证框架在复杂项目上的复用性 |
| 4 | Open Food Facts | 移动端 APP | APP 测试（待定） |

### 当前阶段

阶段 0+1 — simplebank + waynboot-mall 并行推进。

- **simplebank**：HTTP/gRPC 双协议 API 认证自动化；`config.py` 需补 simplebank 段（阶段 0 起步）
- **waynboot**：API + 中间件落库验证 + admin 后台 Selenium UI（练手，非深挖业务）
- **juice-shop**：阶段 2 进场，Playwright + 安全测试；`config.py` 届时再补段
- **性能测试**：waynboot 主战场（Locust + JMeter），simplebank 仅 gRPC 压测，juice-shop 跳过


## 数据库学习路径

waynboot-mall 自带全套中间件：

| 类别 | 产品 | 阶段 |
|------|------|:--:|
| 关系型 | PostgreSQL | 0 |
| 关系型 | MySQL | 1 |
| KV 缓存 | Redis | 1 |
| 搜索引擎 | Elasticsearch | 1 |
| 消息队列 | RabbitMQ | 1 |
| 嵌入式 | SQLite | 2 |

simplebank 入门 PostgreSQL + Redis → waynboot 深入四大中间件（MySQL / Redis / ES / RabbitMQ）→ juice-shop 再补 SQLite（嵌入式）。

## 目录结构

qe-framework/
├── CLAUDE.md                    # 项目规范
├── pyproject.toml
├── src/
│   └── qe_framework/
│       ├── init.py          # version，公共导出
│       ├── core/                # 跨靶场共享
│       │   ├── config.py         #   统一配置（环境变量 + 默认值）
│       │   ├── data_factory.py   #   测试数据工厂（Faker + seed）
│       │   └── base_client.py    #   API 客户端基类
│       ├── targets/              # 靶场隔离
│       │   ├── simplebank/       #   靶场 0：techschool/simplebank
│       │   │   ├── api/          #     API clients (HTTP + gRPC)
│       │   ├── waynboot_mall/    #   靶场 1：waynboot-mall
│       │   │   ├── api/          #     API clients (admin + mobile)
│       │   │   └── ui/           #     Selenium + POM（admin 后台，后续）
│       │   ├── juice_shop/       #   靶场 2：OWASP Juice Shop（未来）
│       │   └── mall/             #   靶场 3：macrozheng/mall（未来）
│       └── ai/                # 测试智能体（未来）
├── tests/
│   ├── conftest.py              #   全局 fixtures + seed 初始化
│   ├── unit/                    #   纯 Python 模块测试（不依赖网络/DB）
│   └── waynboot_mall/
│       ├── conftest.py          #   waynboot 专用 fixtures
│       ├── api/
│       └── ui/
├── docs/
│   └── test-cases/
│       └── waynboot_mall/
└── scripts/



## 技术栈

- Python 3.12+ | Pytest | Requests（API）
- UI 分工：**Selenium** + POM（waynboot admin 老项目后台，简历向）· **Playwright**（juice-shop 复杂 UI E2E）
- 性能：**Locust**（waynboot 主流程）· **JMeter**（简历向压测报告）· ghz（simplebank gRPC 压测）
- 包管理：uv + pyproject.toml
- 报告：Allure（后续阶段）
- 靶场部署：Docker Compose（simplebank 3 容器 + waynboot-mall 8 容器）

## MCP 配置（scope 模型）

| scope | 存储位置 | 生效范围 | `claude mcp add` |
|------|------|------|:--:|
| **user** | `~/.claude.json` 顶层 `mcpServers` | 所有项目 | 需 `-s user` |
| **local** | `~/.claude.json` `projects[<路径>].mcpServers` | 仅当前项目 | **默认**（不写 scope 就是它） |
| **project** | `<项目根>/.mcp.json` | 仅当前项目，提交 git 共享 | 需 `-s project` |
| 旧版全局 | `~/.claude/mcp.json` | 已废弃，2026-09-08 已删除 | — |

> 当前生效配置（2026-09 收尾后）：
> - **user scope**：`playwright` · `github-remote`（官方远程 `api.githubcopilot.com/mcp`，`${GITHUB_PAT}` 引用，不落明文）
> - **local scope**：无
> - **project scope**：qe-framework **无** `.mcp.json`。`pytest-runner`（FastMCP）属 **practice-ai-testing** 项目（其根 `.mcp.json`），qe-framework **未移植**；后续有需要再在本项目建 `.mcp.json` 接入
>
> GitHub 操作统一走 `github-remote`。2026-09-08 已完成收尾：本地 brew `github` 移除、`github-mcp-server` 卸载、`~/.claude/mcp.json` 删除。

> **使用规则（2026-09-08 起）**：新增/改动 MCP 一律 **user scope**（`claude mcp add ... -s user`）。仅当确认是**提交 git、分享给团队**的项目级 MCP 时，先提醒确认再建项目根 `.mcp.json`。默认的 **local** scope（藏在 `~/.claude.json` `projects` 块，本机单项目私有、不共享）不要用。

## 设计原则

1. **靶场隔离**：每个靶场独立的 client/、fixture、test 文件，不跨靶场复用业务逻辑
2. **共享层只放纯工具**：BaseClient、data_factory、config 模式
3. **共性后抽**：写完 2 个电商靶场后再抽象通用 `EcommerceClient` 基类，不过早设计
4. **名字跟着能力走**：不提前把 "agentic" 写进仓库名

## simplebank 环境

- 源码：`~/cloneprojects/simplebank/`（Go + PostgreSQL + Redis）
- 部署：`docker compose up --build`（postgres:14-alpine + redis:7-alpine + api）
- 端口：HTTP `8080` / gRPC `9090` / PostgreSQL `5432`
- 认证：JWT + PASETO，RBAC 权限控制
- 需要：首次跑前执行 `make migrateup` 初始化数据库

## waynboot-mall 环境

- 源码：`~/cloneprojects/waynboot-mall/`（Java，Docker 部署）
- 前端：独立仓库 `waynboot-mobile` + `waynboot-admin`（构建产物在 `front/`）
- 部署文档：`~/cloneprojects/waynboot-mall/DOCKER_MACOS_SETUP.md`
- 测试配置：`~/cloneprojects/waynboot-mall/TESTING_CONFIG.md`

## 编码规范

- 语言：中文沟通，代码与注释使用英文
- 类型注解：所有函数定义使用 Type Hints
- 错误处理：使用具体异常类，禁止裸 `except:`
- 测试模式：arrange-act-assert
- UI 定位优先级：`data-test` 属性 > role/text 语义定位（Playwright `get_by_role` / Selenium `By`）> 其他；禁绝对 XPath
- 禁止：`time.sleep()`、绝对 XPath、硬编码 URL/凭据
