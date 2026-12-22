# AE2S Ponder Legacy 发布状态

## 本地适配：0.4.1

- 依赖 **AE2S / Supergiant 1.2.6**；Minecraft 1.12.2 / Cleanroom 0.4.0 正式版 / Java 25。
- 本地安装包已通过四组合验收；Ponder 可选，观看教程需 1.7.1 或更新版本。保留 84 套 GUI 教程，新增星图不在本次覆盖内。
- [更新说明](docs/releases/0.4.1.md) · [安装包验收](LEGACY-VERIFICATION.md)。本次未推送或创建远程发行。

## 历史发行：0.4.0

- 84 套 GUI 操作教程、78 种原生界面；108 个动画和 109 篇双语页面。
- 使用 Ponder 共享布局树处理完整界面、裁切、动态模式、弹窗和指引框；修正网络状态、样板列表、优先级与修改器等特殊页面。
- 支持 AE2S / Supergiant 1.1.0；Minecraft 1.12.2 / Cleanroom 0.4.0 正式版 / Java 25。
- Ponder 保持可选；安装时最低 1.7.1。不打包前置或开发验证模组。
- 4 项单元测试、11015 项正式基线运行检查通过；[报告与范围](LEGACY-VERIFICATION.md)。
- 生产 SHA-256：`b84391e619975b69c429bfa2712e33b106a1ce2b1b98d39ebc81c88e1970f88b`。
- [GitHub Release](https://github.com/mcyudream/ae2s-ponder-legacy/releases/tag/v0.4.0)；标签流水线强制核对已验收产物与四组合报告。

## 历史开发构建：0.3.0

- 新增 8 套共享 GUI 讲解：机器动画片段、静态页演示卡片、真实机器页 W 引导。
- 支持 AE2S / Supergiant 1.1.0；Minecraft 1.12.2 / Java 25 / Cleanroom 0.4.0 正式版。
- Ponder 保持可选；安装时最低 1.7.0。两项目当前构建由 main CI 提供，不自动发布标签或 GitHub Release。
- 不打包 AE2S、Ponder、Mouse Tweaks 或验证模组；CraftTweaker、GuideME、FTB Quests、Media API 等均非必需。
- 4 项单元测试、1883 项正式基线运行检查通过；[验收记录](LEGACY-VERIFICATION.md)。
- 生产 SHA-256：`c134dd24dff406d417e9d631f17c9a03bf68e6e5a902d6ca379608949c7080a3`。

## 历史已发行：0.2.0

- 版本 **0.2.0**，标签 `v0.2.0`；作者 **yudream**。
- [GitHub Release](https://github.com/mcyudream/ae2s-ponder-legacy/releases/tag/v0.2.0) · [CI](https://github.com/mcyudream/ae2s-ponder-legacy/actions/workflows/ci.yml)。标签 CI 核对验收哈希及四种报告，通过后创建正式版。
- Minecraft 1.12.2 / Java 25 / **Cleanroom 0.4.0 正式版**；支持 **AE2S / Supergiant 1.1.0**。
- Ponder Legacy **1.5.0** 为可选依赖。未安装时正常启动，教程停用；CraftTweaker、GuideME、FTB Quests 和 Media API 均非必需。
- 25 篇双语教程（24 个动画＋静态展示、1 篇静态排障）；[验收记录](LEGACY-VERIFICATION.md) 与 [更新说明](docs/releases/0.2.0.md)。
- 生产 SHA-256：`1f6c095c8859cf0053a431b5c0535a0a45a33d25ac10f3d96eef3c67997e0614`；不打包 AE2S、Ponder 或验证模组。
- CurseForge / Modrinth 尚未发布。
