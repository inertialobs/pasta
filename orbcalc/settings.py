# -*- coding: utf-8 -*-
import copy
import json
import os
import urllib.parse
from pathlib import Path

from . import COMPUTE_DEFAULTS, SYS_DEFAULTS, COMPUTE_FIELDS
from .util import is_num

CONFIG_FILE = Path("pasta.settings.json")

class Settings(dict):
    def __init__(self):
        super().__init__()
        dict.update(self, copy.deepcopy({**SYS_DEFAULTS, **COMPUTE_DEFAULTS}))

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(f"'Settings' has no attribute '{name}'")

    def __setattr__(self, name, value):
        if name in self:
            self[name]=value
        else: raise AttributeError(f"'Settings' has no attribute '{name}'")

    def load_file(self, path=None):
        '''Load from json file'''
        try:
            with open(path or os.path.abspath(CONFIG_FILE), "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            return
        if isinstance(data, dict):
            self.update(data)

    def save_file(self, path=None):
        '''save to json file'''
        with open(path or os.path.abspath(CONFIG_FILE), "w", encoding="utf-8") as f:
            json.dump(dict(self), f, indent=2, ensure_ascii=False)

    def validate(self) -> bool:
        '''validate settings'''
        if not self["host"]:
            raise ValueError("host 不能为空")
        if not (is_num(self["port"]) and isinstance(self["port"], int)
                and 0 <= self["port"] <= 65535):
            raise ValueError(f"port 应为 0-65535 的整数, 实际 {self['port']}")
        if not (is_num(self["jobs"]) and isinstance(self["jobs"], int)
                and 1 <= self["jobs"] <= 256):
            raise ValueError(f"线程数应为 1-256 的整数, 实际 {self['jobs']}")
        for k in ("scan_keep_pct", "refine_keep_pct"):
            if not (is_num(self[k]) and isinstance(self[k], int)
                    and 1 <= self[k] <= 100):
                raise ValueError(f"{k} 应为 1-100 的整数百分比, 实际 {self[k]!r}")
        if not (is_num(self["era_step_d"]) and self["era_step_d"] >= 1):
            raise ValueError("era_step_d 应 >= 1 天")
        cov = self["t0_coverage"]
        if (not isinstance(cov, list) or not cov or len(cov) < 5
                or any(not (is_num(i) and 0 < i <= 1) for i in cov)):
            raise ValueError(f"t0_coverage 应为5项非空列表, 每项 0<i<=1, 实际 {cov!r}")
        eph = self["ephemerides"]
        if not isinstance(eph, list) or any(not isinstance(x, str) for x in eph):
            raise ValueError(f"ephemerides 应为字符串列表, 实际 {eph!r}")
        proxy = str(self.get("network_proxy") or "").strip()
        if proxy:
            if any(c.isspace() for c in proxy):
                raise ValueError(f"代理地址不能包含空白字符, 实际 {proxy!r}")
            parsed = urllib.parse.urlsplit(proxy if "://" in proxy else "http://" + proxy)
            try:
                parsed.port                       # 触发非法端口校验
            except ValueError:
                raise ValueError(f"代理端口非法, 实际 {proxy!r}")
            if parsed.scheme not in ("http", "https", "socks4", "socks5") or not parsed.hostname:
                raise ValueError("代理协议应为 http/https/socks4/socks5")
        return True

    def update(self, d:dict):
        '''update config'''
        patch = {k: v for k, v in (d or {}).items() if k in self}
        # 先在候选副本上校验, 通过后再提交, 避免校验失败时把全局对象改脏
        cand = Settings()
        dict.update(cand, self)
        dict.update(cand, patch)
        cand.validate()
        dict.update(self, patch)

settings = Settings()


def resolve_compute(config: dict, jobs: int | None = None) -> dict:
    """任务 config -> COMPUTE 字段 (缺省回退全局 settings) + jobs 覆盖 + 校验。"""
    c = {k: config.get(k, settings[k]) for k in COMPUTE_FIELDS}
    if jobs and jobs > 0:
        c["jobs"] = int(jobs)
    probe = Settings()
    dict.update(probe, settings)
    dict.update(probe, c)
    probe.validate()
    return c
