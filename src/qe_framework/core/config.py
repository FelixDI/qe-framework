"""Centralized test configuration for qe-framework.

All connection parameters for the waynboot-mall target live here. Values come from
``WAYNBOOT_*`` environment variables, falling back to the local Docker stack defaults
so the suite runs out-of-the-box on a dev machine while CI overrides via env.

Contract source: TESTING_CONFIG.md (see memory: waynboot-test-env).
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from functools import lru_cache


def _env_int(name: str, default: int) -> int:
    """Read an int env var; raise a clear error instead of a cryptic ValueError."""
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return int(raw)
    except ValueError as exc:
        raise ValueError(f"Env var {name}={raw!r} must be an integer") from exc


@dataclass(frozen=True)
class MySQLConfig:
    host: str = "localhost"
    port: int = 3306
    user: str = "root"
    password: str = "@@123456Java"
    database: str = "wayn_shop"

    @classmethod
    def from_env(cls) -> MySQLConfig:
        d = cls()  # local-docker defaults, overridden by env when present
        return cls(
            host=os.getenv("WAYNBOOT_MYSQL_HOST", d.host),
            port=_env_int("WAYNBOOT_MYSQL_PORT", d.port),
            user=os.getenv("WAYNBOOT_MYSQL_USER", d.user),
            password=os.getenv("WAYNBOOT_MYSQL_PASSWORD", d.password),
            database=os.getenv("WAYNBOOT_MYSQL_DATABASE", d.database),
        )


@dataclass(frozen=True)
class RedisConfig:
    host: str = "localhost"
    port: int = 6379
    password: str = "Aa@@1688"

    @classmethod
    def from_env(cls) -> RedisConfig:
        d = cls()
        return cls(
            host=os.getenv("WAYNBOOT_REDIS_HOST", d.host),
            port=_env_int("WAYNBOOT_REDIS_PORT", d.port),
            password=os.getenv("WAYNBOOT_REDIS_PASSWORD", d.password),
        )


@dataclass(frozen=True)
class RabbitMQConfig:
    host: str = "localhost"
    port: int = 5672
    user: str = "guest"
    password: str = "guest"

    @classmethod
    def from_env(cls) -> RabbitMQConfig:
        d = cls()
        return cls(
            host=os.getenv("WAYNBOOT_RABBITMQ_HOST", d.host),
            port=_env_int("WAYNBOOT_RABBITMQ_PORT", d.port),
            user=os.getenv("WAYNBOOT_RABBITMQ_USER", d.user),
            password=os.getenv("WAYNBOOT_RABBITMQ_PASSWORD", d.password),
        )


@dataclass(frozen=True)
class ElasticsearchConfig:
    host: str = "localhost"
    port: int = 9200
    user: str = "elastic"
    # Upstream stores the password WITH surrounding double quotes — keep them literal.
    password: str = '"123456"'

    @classmethod
    def from_env(cls) -> ElasticsearchConfig:
        d = cls()
        return cls(
            host=os.getenv("WAYNBOOT_ES_HOST", d.host),
            port=_env_int("WAYNBOOT_ES_PORT", d.port),
            user=os.getenv("WAYNBOOT_ES_USER", d.user),
            password=os.getenv("WAYNBOOT_ES_PASSWORD", d.password),
        )


@dataclass(frozen=True)
class ApiConfig:
    mobile_base_url: str = "http://localhost:82"
    admin_base_url: str = "http://localhost:81"

    @classmethod
    def from_env(cls) -> ApiConfig:
        d = cls()
        return cls(
            mobile_base_url=os.getenv("WAYNBOOT_MOBILE_API", d.mobile_base_url),
            admin_base_url=os.getenv("WAYNBOOT_ADMIN_API", d.admin_base_url),
        )


@dataclass(frozen=True)
class Config:
    """Top-level config aggregating every service's settings."""

    mysql: MySQLConfig = field(default_factory=MySQLConfig)
    redis: RedisConfig = field(default_factory=RedisConfig)
    rabbitmq: RabbitMQConfig = field(default_factory=RabbitMQConfig)
    elasticsearch: ElasticsearchConfig = field(default_factory=ElasticsearchConfig)
    api: ApiConfig = field(default_factory=ApiConfig)

    @classmethod
    def from_env(cls) -> Config:
        return cls(
            mysql=MySQLConfig.from_env(),
            redis=RedisConfig.from_env(),
            rabbitmq=RabbitMQConfig.from_env(),
            elasticsearch=ElasticsearchConfig.from_env(),
            api=ApiConfig.from_env(),
        )


@lru_cache(maxsize=1)
def get_config() -> Config:
    """Return the process-wide, env-resolved config (built once, then cached)."""
    return Config.from_env()


__all__ = [
    "MySQLConfig",
    "RedisConfig",
    "RabbitMQConfig",
    "ElasticsearchConfig",
    "ApiConfig",
    "Config",
    "get_config",
]
