# Changelog

All notable changes to PASTA. / PASTA 主要变更记录。

## [0.2.1] - 2026-12-07

### Added / 新增

- WebUI internationalization with `简体中文 (zh-CN)` and `English (en-US)`;
  switch languages under **System settings → Interface**, default Chinese,
  remembered per browser via `localStorage`. The English UI uses Mission
  terminology for a submitted task, and Plotly chart body tags are localized.
  / WebUI 国际化，支持 `简体中文 (zh-CN)` 与 `English (en-US)`；可在
  **系统设置 → 界面** 切换语言，默认中文，按浏览器通过 `localStorage` 记忆。
  英文界面中一次提交的“任务”统一称为 Mission，Plotly 图内的天体 TAG 同步本地化。
- Global network proxy setting shared by all online features (currently JPL
  Horizons), with protocol (http/https/socks4/socks5) + Host + Port fields;
  useful when `ssd.jpl.nasa.gov` is unreachable but a local proxy is available.
  / 新增全局网络代理设置，所有在线功能共用（当前为 JPL Horizons），支持
  协议 (http/https/socks4/socks5) + Host + Port；适用于 `ssd.jpl.nasa.gov`
  无法直连但本地有代理的情况。

### Changed / 变更

- System settings are reorganized into WebUI and proxy groups. The external
  ephemeris list fills the available modal height and scrolls internally.
  / 系统设置重构为 WebUI 与代理两组；外部星历列表自动填充弹窗可用高度，
  仅在列表内部滚动。

## [0.2.0] - 2026-12-04

### Added / 新增

- External SPICE ephemeris support from `ephemeris/*.bsp`, sidecar metadata,
  and kernel bodies in the body picker.
  / 支持 `ephemeris/*.bsp` 外部 SPICE 星历、旁挂元数据，以及 kernel 天体进入行星下拉。
- JPL Horizons search, asynchronous download, progress reporting, overwrite,
  and kernel deletion.
  / 支持 JPL Horizons 搜索、异步下载、进度、覆盖和星历删除。
- Per-leg Lambert solution selection: 1/2, 3, and 4.
  / 每腿可选择 Lambert 解：1/2、3、4。
- Leg orbital elements and departure/arrival v∞ vectors in `result.json`,
  `plot.json`, and the web result view.
  / 在 `result.json`、`plot.json` 和网页结果中输出每段轨道根数及出射/到达 v∞ 矢量。
- Redesigned task UI with history, detail tabs, fork, per-task URLs, and
  running log improvements.
  / 任务 UI 重做：历史、详情页签、fork、独立任务 URL、运行日志改进。
- Searchable body picker, per-leg transfer-type controls, and richer result
  table/hover views.
  / 可搜索天体选择、每腿转移类型、结果表与悬停信息增强。
- Expanded test suite, test kernel tools, CI, and documentation.
  / 扩充测试、测试星历工具、CI 和文档。

### Changed / 变更

- Upgraded to pykep 3.1.0 and pygmo 2.20.0; Python 3.13 is required.
  / 升级到 pykep 3.1.0、pygmo 2.20.0；要求 Python 3.13。
- Logs now print a one-line `[best]` summary instead of the full formatted report.
  / 日志改为一行 `[best]` 摘要，不再输出完整格式化报告。
- Test suite consolidated and parameterized to reduce redundant cases.
  / 测试合并并参数化，减少重复用例。

### Fixed / 修复

- Invalid kernels are flagged instead of exposing invalid NAIF ids.
  / 损坏/不兼容 kernel 会告警，不再暴露非法 NAIF。
- Moonless-planet barycenter ids map to built-in planet tags.
  / 无卫星行星质心 NAIF 映射到内置行星。
- Candidate decode failures no longer break sorting/pick-best.
  / 候选解码失败不再破坏排序/选优。
- xnes results are clamped back into bounds.
  / xnes 结果会夹回边界。
- Job lifecycle and ephemeris overwrite/delete edge cases are hardened.
  / 加固任务生命周期及星历覆盖/删除边界情况。

### Removed / 移除

- Formatted solution report in `log.txt`.
  / 移除 `log.txt` 中的完整格式化报告。
- Hardcoded extra NAIF display names.
  / 移除硬编码的额外 NAIF 名称。
- Unused frontend leftovers and unnecessary presets.
  / 移除未使用的前端残留和多余预设。

### Upgrade notes / 升级说明

- Python 3.13 is required.
  / 需要 Python 3.13。
- pykep 3.1.0 and pygmo 2.20.0 are pinned.
  / 固定使用 pykep 3.1.0、pygmo 2.20.0。
- Existing presets and configs remain compatible.
  / 现有预设和配置保持兼容。

## [0.1.0] - 2026-10-04

- Initial public release.
  / 首个公开版本。
