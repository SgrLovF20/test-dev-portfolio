"""接口自动化 —— 被测对象：jsonplaceholder 免费 REST API（无需鉴权）。

本文件演示一个"能写进简历"的接口自动化用例集，覆盖：
  1. 单资源查询：状态码 + 响应字段断言
  2. 列表查询：返回结构（数组）断言
  3. 创建资源：POST 后状态码 201 + 回显字段校验
  4. 参数化：同一逻辑、多组输入批量验证
  5. 性能基线：响应耗时不超过阈值

本地运行（只跑接口用例，不碰 UI）：
    pytest tests/test_api.py -v

说明：jsonplaceholder 是公开的练习用 API，返回固定的假数据，适合做自动化 demo。
真正项目中把 BASE_URL 换成你们系统的网关地址、再补上鉴权头即可。
"""

import pytest

from api.client import ApiClient

# 被测系统地址（练习用，免费、无需登录）
BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def client():
    """每个测试前建一个客户端，结束后关掉连接。"""
    c = ApiClient(BASE_URL)
    yield c
    c.close()


def test_get_single_post_status_and_fields(client):
    """查询单条 post：状态码 200，且返回结构包含关键字段。"""
    resp = client.get("/posts/1")
    assert resp.status_code == 200

    body = resp.json()
    # 关键字段必须存在，否则下游断言会直接 KeyError
    assert body["id"] == 1
    assert "userId" in body
    assert "title" in body
    assert "body" in body


def test_list_posts_returns_array(client):
    """查询 post 列表：应返回数组，且数量合理（练习接口返回 100 条）。"""
    resp = client.get("/posts")
    assert resp.status_code == 200

    data = resp.json()
    assert isinstance(data, list)
    assert len(data) == 100


@pytest.mark.parametrize(
    "post_id, expected_title_substring",
    [
        (1, "sunt aut"),
        (2, "qui est"),
        (3, "ea molestias"),
    ],
)
def test_get_post_title_parametrized(client, post_id, expected_title_substring):
    """参数化：对不同 post 校验标题包含预期子串。"""
    resp = client.get(f"/posts/{post_id}")
    assert resp.status_code == 200
    assert expected_title_substring in resp.json()["title"]


def test_create_post_returns_201(client):
    """创建 post：POST 后服务端应返回 201，并回显提交的内容。"""
    payload = {"title": "测开练习", "body": "hello api test", "userId": 1}
    resp = client.post("/posts", json=payload)

    assert resp.status_code == 201
    created = resp.json()
    assert created["title"] == "测开练习"
    assert created["body"] == "hello api test"


def test_response_time_within_baseline(client):
    """性能基线：单次查询响应耗时应低于 3 秒。"""
    resp = client.get("/posts/1")
    assert resp.status_code == 200
    assert resp.elapsed.total_seconds() < 3
