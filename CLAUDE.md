# qe-framework — 多靶场自动化测试架构

## 项目定位

- **当前**：多靶场自动化测试框架（Python 库，`uv init --lib`）
- **演进路线**：qe-framework → qe-platform → agentic-qe-platform
  - 阶段 1：打基础，建立测试架构能力（waynboot-mall + mall 两个电商练手）
  - 阶段 2：多靶场 + CI + 报告 + 可复制的平台（juice-shop 补上安全测试）
  - 阶段 3：AI Agent 自主决策测试（agent/ 成为核心）
- GitHub 仓库名可在 Settings 里随时改，URL 自动重定向

## 学习路径（靶场顺序）



waynboot-mall  →  juice-shop  →  mall  →  smooth-app  →  测试智能体
(后端深度)       (前端+安全)    (企业级)    (APP 测试)          (agent)



| 阶段 | 靶场 | 技术栈 | 重点学习 |
|:--:|------|------|------|
| 1 | waynboot-mall | Spring Boot / MySQL / Redis / ES / RabbitMQ | API 自动化 + 数据库验证 + 中间件测试 + Locust 性能测试 |
| 2 | juice-shop | Node.js / SQLite / PostgreSQL | Playwright E2E UI 自动化 + 安全测试（越权、注入、Token 攻击） |
| 3 | mall | Spring Boot（重型） | 企业级电商，数十万行代码，验证框架在复杂项目上的复用性 |
| 4 | Open Food Facts | 移动端 APP | APP 测试（待定） |

### 当前阶段

阶段 1 — waynboot-mall，聚焦 API 自动化体系搭建,四大核心中间件。


## 数据库学习路径

waynboot-mall 自带全套中间件：

| 类别 | 产品 | 阶段 |
|------|------|:--:|
| 关系型 | MySQL | 1 |
| KV 缓存 | Redis | 1 |
| 搜索引擎 | Elasticsearch | 1 |
| 消息队列 | RabbitMQ | 1 |
| 嵌入式 | SQLite | 3 |
| 关系型 | PostgreSQL | 3 |

前 4 个在 waynboot 阶段就能深入（DbValidator、缓存击穿测试、搜索排序、异步消息），后 2 个留给 juice-shop。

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
│       │   ├── waynboot_mall/    #   靶场 1：waynboot-mall
│       │   │   ├── api/          #     API clients (admin + mobile)
│       │   │   └── ui/           #     Page objects（后续）
│       │   ├── mall/             #   靶场 2：macrozheng/mall（未来）
│       │   └── juice_shop/       #   靶场 3：OWASP Juice Shop（未来）
│       └── ai/                # 测试智能体（未来）
├── tests/
│   ├── conftest.py              #   全局 fixtures + seed 初始化
│   └── waynboot_mall/
│       ├── conftest.py          #   waynboot 专用 fixtures
│       ├── api/
│       └── ui/
├── docs/
│   └── test-cases/
│       └── waynboot_mall/
└── scripts/



## 技术栈

- Python 3.12+ | Pytest | Playwright（UI） | Requests（API）
- 包管理：uv + pyproject.toml
- 报告：Allure（后续阶段）
- 靶场部署：Docker Compose（waynboot-mall 8 容器已跑通）

## 设计原则

1. **靶场隔离**：每个靶场独立的 client/、fixture、test 文件，不跨靶场复用业务逻辑
2. **共享层只放纯工具**：BaseClient、data_factory、config 模式
3. **共性后抽**：写完 2 个电商靶场后再抽象通用 `EcommerceClient` 基类，不过早设计
4. **名字跟着能力走**：不提前把 "agentic" 写进仓库名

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
- UI 定位优先级：`data-test` > `get_by_role` > `get_by_text`
- 禁止：`time.sleep()`、绝对 XPath、硬编码 URL/凭据
