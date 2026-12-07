# -*- coding: utf-8 -*-
"""全局出站网络: 统一读取 settings["network_proxy"], 供所有在线功能使用。

- proxy_url(): 规范化后的代理地址 (空 = 直连/沿用环境变量与系统代理)
- urlopen(): 每次调用按当前设置选择代理, 设置保存后立即生效
- install(): 把同一代理装入 urllib 全局 opener, 兼容直接调用
  urllib.request.urlopen 的代码 (含后续新增功能)

说明: 支持 http/https/socks4/socks5 (socks 需要 PySocks); 省略协议时按 http 处理;
显式代理覆盖 HTTP(S)_PROXY 环境变量与系统代理。
"""
from __future__ import annotations

import urllib.parse
import urllib.request


def proxy_url(raw: str | None = None) -> str:
    """规范化代理地址; raw 为 None 时读取全局 settings。"""
    if raw is None:
        from .settings import settings
        raw = settings.get("network_proxy")
    p = str(raw or "").strip()
    if p and "://" not in p:
        p = "http://" + p
    return p


def _socks_opener(p: str):
    """SOCKS4/SOCKS5 opener (需要 PySocks); 不可用时给出明确提示。"""
    try:
        import socks
        from sockshandler import SocksiPyHandler
    except ImportError as e:
        raise RuntimeError("使用 SOCKS 代理需要安装 PySocks (pip install PySocks)") from e
    parsed = urllib.parse.urlsplit(p)
    kind = socks.SOCKS5 if parsed.scheme == "socks5" else socks.SOCKS4
    return urllib.request.build_opener(
        SocksiPyHandler(kind, parsed.hostname, parsed.port or 1080, rdns=True))


def build_opener(proxy: str | None = None):
    """构造 opener: http(s) 用 ProxyHandler, socks 用 PySocks, 空代理用默认。"""
    p = proxy_url(proxy)
    if not p:
        return urllib.request.build_opener()
    scheme = urllib.parse.urlsplit(p).scheme.lower()
    if scheme in ("socks4", "socks5"):
        return _socks_opener(p)
    return urllib.request.build_opener(
        urllib.request.ProxyHandler({"http": p, "https": p}))


def install(proxy: str | None = None) -> None:
    """安装全局 urllib opener; 空代理恢复默认 (环境变量/系统代理)。"""
    urllib.request.install_opener(build_opener(proxy))


def urlopen(url: str, timeout: float | None = None):
    """按当前代理设置打开 URL。"""
    p = proxy_url()
    if not p:
        return urllib.request.urlopen(url, timeout=timeout)
    return build_opener(p).open(url, timeout=timeout)
