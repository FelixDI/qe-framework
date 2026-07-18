"""Unit tests for qe_framework.core.config — default values and env-var overrides."""

from __future__ import annotations

import os
from unittest import mock

import pytest

from qe_framework.core.config import (
    MySQLConfig,
    RedisConfig,
    RabbitMQConfig,
    ElasticsearchConfig,
    ApiConfig,
    Config,
    get_config,
    _env_int,
)


# ---------------------------------------------------------------------------
# _env_int 工具函数
# ---------------------------------------------------------------------------
class TestEnvInt:
    def test_returns_default_when_env_not_set(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            assert _env_int("MISSING", 3306) == 3306

    def test_parses_valid_int(self) -> None:
        with mock.patch.dict(os.environ, {"PORT": "5432"}, clear=True):
            assert _env_int("PORT", 3306) == 5432

    def test_raises_on_non_int(self) -> None:
        with mock.patch.dict(os.environ, {"PORT": "abc"}, clear=True):
            with pytest.raises(ValueError, match="must be an integer"):
                _env_int("PORT", 3306)


# ---------------------------------------------------------------------------
# 各子配置默认值
# ---------------------------------------------------------------------------
class TestMySQLConfig:
    def test_defaults_match_local_docker(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            c = MySQLConfig.from_env()
            assert c.host == "localhost"
            assert c.port == 3306
            assert c.user == "root"
            assert c.password == "@@123456Java"
            assert c.database == "wayn_shop"

    def test_env_override(self) -> None:
        env = {
            "WAYNBOOT_MYSQL_HOST": "db.example.com",
            "WAYNBOOT_MYSQL_PORT": "3307",
            "WAYNBOOT_MYSQL_USER": "tester",
            "WAYNBOOT_MYSQL_PASSWORD": "secret",
            "WAYNBOOT_MYSQL_DATABASE": "test_db",
        }
        with mock.patch.dict(os.environ, env, clear=True):
            c = MySQLConfig.from_env()
            assert c.host == "db.example.com"
            assert c.port == 3307
            assert c.user == "tester"
            assert c.password == "secret"
            assert c.database == "test_db"


class TestRedisConfig:
    def test_defaults_match_local_docker(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            c = RedisConfig.from_env()
            assert c.host == "localhost"
            assert c.port == 6379
            assert c.password == "Aa@@1688"


class TestRabbitMQConfig:
    def test_defaults_match_local_docker(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            c = RabbitMQConfig.from_env()
            assert c.host == "localhost"
            assert c.port == 5672
            assert c.user == "guest"
            assert c.password == "guest"


class TestElasticsearchConfig:
    def test_password_keeps_double_quotes(self) -> None:
        """上游配置密码含双引号，不得被删除。"""
        with mock.patch.dict(os.environ, {}, clear=True):
            c = ElasticsearchConfig.from_env()
            assert c.password == '"123456"'
            assert c.password != "123456"


class TestApiConfig:
    def test_defaults_match_local_docker(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            c = ApiConfig.from_env()
            assert c.mobile_base_url == "http://localhost:82"
            assert c.admin_base_url == "http://localhost:81"


# ---------------------------------------------------------------------------
# 顶层 Config 聚合 + 缓存
# ---------------------------------------------------------------------------
class TestConfig:
    def test_from_env_builds_all_sub_configs(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            c = Config.from_env()
            assert isinstance(c.mysql, MySQLConfig)
            assert isinstance(c.redis, RedisConfig)
            assert isinstance(c.rabbitmq, RabbitMQConfig)
            assert isinstance(c.elasticsearch, ElasticsearchConfig)
            assert isinstance(c.api, ApiConfig)

    def test_frozen_prevents_mutation(self) -> None:
        c = MySQLConfig()
        with pytest.raises(Exception):  # dataclass frozen → __setattr__ raises
            c.host = "mutated"  # type: ignore[misc]


class TestGetConfig:
    def test_returns_same_instance_due_to_cache(self) -> None:
        get_config.cache_clear()
        with mock.patch.dict(os.environ, {}, clear=True):
            a = get_config()
            b = get_config()
            assert a is b

    def test_cache_clear_rebuilds(self) -> None:
        get_config.cache_clear()
        with mock.patch.dict(os.environ, {}, clear=True):
            a = get_config()
        get_config.cache_clear()
        with mock.patch.dict(os.environ, {"WAYNBOOT_MOBILE_API": "http://ci:82"}, clear=True):
            b = get_config()
        assert a is not b
        assert b.api.mobile_base_url == "http://ci:82"
