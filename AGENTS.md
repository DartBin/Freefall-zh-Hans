# AGENTS.md — 给 AI 编程助手的操作说明

本仓库是 **Freefall**（`walidboulanouar/freefall`，macOS 14+ 语音/屏幕控制开源软件）的简体中文汉化包。

## 目标与范围

- 目标：让 Freefall macOS App 及 App 侧交互显示简体中文。
- 目标上游版本：`v0.2.0`，提交 `027b9aa`。
- **不要翻译**：
  - WebSocket 协议字段/事件名/错误码（如 `off_target_window`、`mode_unavailable`、`capture_start`）。
  - 模型命令关键字与命令语法（`click`、`type`、`press`、`move`、`say`、`done`、`draw` 等）。
  - 环境变量名、Keychain 服务名、JSON 键、URL scheme。
  - 品牌名（Freefall、OpenAI、Anthropic、Gemini、Claude、ChatGPT、Codex、Hugging Face 等）。
  - 测试期望的英文文案：单元测试在 `xctest` / 未设置 `FREEFALL_UI_LANG` 的环境下必须仍然得到英文。
- **必须保留格式占位符**：`%@`、`%d`、`%ld`、`%.1f`、`%1$@`、`%%` 的顺序/类型/数量必须与英文键匹配。

## 如何安装（给 AI 执行）

```bash
git clone https://github.com/walidboulanouar/freefall
cd freefall
git checkout 027b9aa   # 或 v0.2.0
git apply /path/to/Freefall-zh-Hans/freefall-zh-Hans.patch
make app
```

或：

```bash
./apply-zh-hans.sh /path/to/freefall
```

成功后 App 位于 `app/build/Freefall.app`。

## 架构与文件映射

补丁把下面这些文件加入/修改到 Freefall 仓库：

| 目标路径 | 作用 |
| --- | --- |
| `scripts/zh_hans.py` | 所有 App/Core 界面译文字典 + 生成 `.strings` + `--check` |
| `app/Resources/zh-Hans.lproj/Localizable.strings` | 自动生成，勿手改（改 `scripts/zh_hans.py` 后重新生成） |
| `app/Resources/zh-Hans.lproj/InfoPlist.strings` | 自动生成，macOS 权限授权说明 |
| `app/Sources/FreefallCore/L10n.swift` | `L("key")` / `L("format %@", args)`，测试环境默认返回英文 |
| `app/Resources/Freefall-Info.plist` | 开发区域/本地化声明为中文 |
| `app/scripts/bundle.sh` | 把 `zh-Hans.lproj` 复制进 App 包 |
| `src/freefall/i18n.py` | Python 大脑侧 `tr()`、`tr_reason()`、`FREEFALL_UI_LANG` / `session.create.ui_lang` |
| `src/freefall/instant.py` | 中文即时指令（滚动、翻页、标签、缩放、点击、输入、打开等） |
| `src/freefall/brain/prompt.py`、`src/freefall/live/agent.py` | 要求模型用简体中文输出用户可见文本 |
| `src/freefall/server/session.py`、`dispatch.py` | App 可见的大脑错误/任务消息本地化 |
| `src/freefall/providers/fake.py` | Demo/演练脚本中的中文提示 |
| `app/Sources/FreefallApp/*.swift`、`FreefallClient/UI/*.swift`、`FreefallCore/*.swift` | 运行时拼接文本、AppKit 菜单/弹窗、状态/错误/确认等改用 `L(...)` 或本地化函数 |

## 修改翻译的流程

1. 修改 `scripts/zh_hans.py` 中的 `UI` 字典（英文原文键 -> 简体中文）。
2. 运行：

```bash
python3 scripts/zh_hans.py
plutil -lint app/Resources/zh-Hans.lproj/Localizable.strings app/Resources/zh-Hans.lproj/InfoPlist.strings
```

3. 检查漏翻：

```bash
python3 scripts/zh_hans.py --check
```

   `--check` 会列出候选 UI 字面量；注意它可能包含少量非 UI 字面量（例如 `FixtureApp`、代码注释），请人工判断。

4. 如果需要新增本地化调用：
   - Swift 中 `String` 变量、AppKit 字符串、格式化文本统一用 `L("...")` 或 `L("格式 %@", 参数)`。
   - SwiftUI 纯字面量（`Text("...")`、`Button("...")` 等）由系统自动查 `Localizable.strings`。
   - Python 大脑侧新增 App 可见文案用 `src/freefall/i18n.py` 的 `tr("...", 参数=...)`。
5. 重新构建：`make app`（或 `app/scripts/bundle.sh`）。

## 验证

在 Freefall 仓库根目录：

```bash
# Python 测试（未设置 FREEFALL_UI_LANG，必须仍全部通过）
.venv/bin/python -m pytest -q

# Swift 测试（必须用项目脚本，以加载 Command Line Tools 的 Testing.framework）
app/scripts/test.sh

# 中文默认行为快速检查
FREEFALL_UI_LANG=zh-Hans .venv/bin/python -c \
  "from freefall.instant import match; print(match('向下滚动', platform='macos'))"

# 构建并自检
app/build/Freefall.app/Contents/MacOS/Freefall --self-test /tmp/ff-self
# 期望 result.json 中 ok=true，said 为中文
```

## 重要约束

- 测试默认环境不能变成中文：`L10n.isEnabled` 只在 App bundle 或显式 `FREEFALL_LANG=zh*` 时开启；
  Python `is_zh()` 只在 `FREEFALL_UI_LANG` 为 `zh*` 或 `session.create.ui_lang` 为 `zh*` 时开启。
- 不要破坏 App 自动本地化的查找链：`Freefall.app/Contents/Resources/zh-Hans.lproj/Localizable.strings`
  必须由 `bundle.sh` 复制，`Freefall-Info.plist` 的开发区域/本地化列表保持中文声明。
- 不要提交个人 API Key、`~/Library/Application Support/Freefall/`、`.venv`、`app/build`、`.build` 或
  `/tmp` 下的测试输出。
- 新增/变更中文翻译后，记得同时更新本仓库的 `freefall-zh-Hans.patch` 与 `source/`
  下的参考文件（见下节）。

## 更新本汉化包仓库

如果在上游 Freefall 的改动基础上更新了汉化：

```bash
# 在 Freefall 仓库里生成完整补丁（包含新增文件）
git add -N app/Resources/zh-Hans.lproj app/Sources/FreefallCore/L10n.swift scripts/zh_hans.py src/freefall/i18n.py
git diff > /path/to/Freefall-zh-Hans/freefall-zh-Hans.patch
git reset

# 同步参考源文件
cp scripts/zh_hans.py /path/to/Freefall-zh-Hans/source/scripts/
cp src/freefall/i18n.py /path/to/Freefall-zh-Hans/source/src/freefall/
cp app/Resources/zh-Hans.lproj/*.strings /path/to/Freefall-zh-Hans/source/app/Resources/zh-Hans.lproj/
cp app/Sources/FreefallCore/L10n.swift /path/to/Freefall-zh-Hans/source/app/Sources/FreefallCore/
```

提交前用干净 clone 验证补丁可应用：

```bash
git clone https://github.com/walidboulanouar/freefall /tmp/ffclean
cd /tmp/ffclean && git apply --check /path/to/Freefall-zh-Hans/freefall-zh-Hans.patch
```

## 已知限制

- `freefall doctor` 等终端 CLI 输出仍以英文为主。
- 旧历史记录、模型自行生成的英文文本不会被追溯翻译。
- 未签名/重建签名的 App 在 macOS 上可能重新触发权限询问，属系统行为。
