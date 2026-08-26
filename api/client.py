"""轻量 HTTP 客户端，封装 requests，供接口测试用例复用。"""

import requests


class ApiClient:
    """对某个 base_url 下的接口做统一封装。"""

    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        # 用 Session 复用连接，更接近真实客户端的性能表现
        self.session = requests.Session()
        self.timeout = timeout

    def _full_url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs):
        return self.session.get(self._full_url(path), timeout=self.timeout, **kwargs)

    def post(self, path: str, **kwargs):
        return self.session.post(self._full_url(path), timeout=self.timeout, **kwargs)

    def put(self, path: str, **kwargs):
        return self.session.put(self._full_url(path), timeout=self.timeout, **kwargs)

    def delete(self, path: str, **kwargs):
        return self.session.delete(self._full_url(path), timeout=self.timeout, **kwargs)

    def close(self):
        self.session.close()
