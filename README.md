# Freefall 简体中文汉化包（Freefall-zh-Hans）

[Freefall](https://github.com/walidboulanouar/freefall) 的简体中文汉化补丁与翻译源文件。
目标版本：`v0.2.0`（上游 `027b9aa`）。只改界面与交互文案，不改协议、安全规则和执行逻辑。

## 直接使用（打补丁并重新构建）

需要：macOS 14+、Swift 6（Command Line Tools 即可）、Python 3.11+ 或 `uv`。

```bash
# 1. 取得上游 Freefall
git clone https://github.com/walidboulanouar/freefall
cd freefall

# 2. 应用本仓库的补丁
git apply ../Freefall-zh-Hans/freefall-zh-Hans.patch

# 3. 一键安装 Python 大脑并重建中文版 App
make app
open app/build/Freefall.app
```

也可以使用本仓库的辅助脚本（自动检查补丁并执行 `make app`）：

```bash
./apply-zh-hans.sh /path/to/freefall
```

> 重新签名后 macOS 可能会重新要求屏幕录制、辅助功能、麦克风等权限，这是系统行为。

## 汉化内容

- macOS App 全部界面：弹出面板、首次设置向导、设置页、历史记录、菜单栏与右键菜单、更新弹窗、权限提示、错误/状态提示。
- 悬浮助手与确认胶囊：正在聆听、正在思考、正在操作、等待你的确认、已暂停、错误、完成等，以及“立即 / 取消 / 复制 / 关闭”。
- Python 大脑回传给 App 的消息和模型回复语言提示（`say`、`done`、`answer`、`note`、任务摘要默认简体中文；命令关键字仍为英文）。
- 中文即时指令：`向下滚动`、`往下滚 2 次`、`下一页`、`下一个标签页`、`放大`、`缩小`、`刷新`、`撤销`、`点击`、`双击`、右键点击、`输入“你好”`、`打开 Safari`、`再来一次` 等。
- 中文文件夹名：`打开下载`、`桌面`、`文稿` 等。
- 保留原文的专有名词：Freefall、OpenAI、Anthropic、Gemini、Claude、ChatGPT、Codex、API 环境变量名等。

## 仓库内容

| 文件 | 说明 |
| --- | --- |
| `freefall-zh-Hans.patch` | 可直接 `git apply` 的完整补丁（56 个文件） |
| `汉化说明.md` | 面向使用者的中文安装、维护、回退说明 |
| `AGENTS.md` | **给 AI 编程助手读取的操作说明**（规则、路径、验证方式） |
| `llms.txt` | 给 LLM/AI 的简短索引 |
| `apply-zh-hans.sh` | 将补丁应用到 Freefall 源码并重建的脚本 |
| `source/scripts/zh_hans.py` | 全部界面译文与 `.strings` 生成器 |
| `source/src/freefall/i18n.py` | Python 大脑侧中文文案与触发逻辑 |
| `source/app/Resources/zh-Hans.lproj/` | 生成的 `Localizable.strings`、`InfoPlist.strings` |
| `source/app/Sources/FreefallCore/L10n.swift` | Swift 侧 `L(...)` 本地化辅助 |

## 修改翻译

译文唯一来源是 `scripts/zh_hans.py`（在 Freefall 仓库中位于 `scripts/zh_hans.py`）：

```bash
python3 scripts/zh_hans.py       # 重新生成 zh-Hans.lproj/*.strings
make app                         # 重建 App
```

未设置 `FREEFALL_LANG=en` / `FREEFALL_UI_LANG=en` 时默认显示中文；测试与 CLI 仍以英文断言运行。

## 临时切回英文 / 回退

```bash
# 仅动态 Swift 文本切回英文
FREEFALL_LANG=en open app/build/Freefall.app

# 彻底回退
git apply -R freefall-zh-Hans.patch
make app
```

## 已知说明

- Freefall 命令行（如 `freefall doctor`、`--help`）大部分仍为英文；主要汉化对象是 macOS App 及其大脑消息。
- 模型生成的自由文本语言取决于模型；补丁已提示模型优先使用简体中文，但旧历史记录中的英文不会被改写。
- 本仓库不包含签名后的安装包二进制，请按上面的步骤自行构建。
