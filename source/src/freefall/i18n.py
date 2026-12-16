"""Simplified Chinese UI strings for the brain and CLI.

The macOS app sets FREEFALL_UI_LANG=zh-Hans when it starts the brain (see
BrainLaunch.childEnvironment). Tests and terminal runs leave it unset and keep
the English source strings, so the protocol and test expectations do not move.
"""

from __future__ import annotations

import os
import re

ZH_HANS = "zh-Hans"

_override: str | None = None


def set_ui_language(lang: str | None) -> None:
    """Use the language a connected client named in session.create."""
    global _override
    _override = lang.strip() if isinstance(lang, str) and lang.strip() else None


def ui_language() -> str:
    """The app's UI language, or "" when not running under the app."""
    if _override is not None:
        return _override
    return os.environ.get("FREEFALL_UI_LANG", "").strip()


def is_zh() -> bool:
    return ui_language().lower().startswith("zh")


def tr(text: str, /, **kwargs: object) -> str:
    """Translate one app-facing sentence, formatting `kwargs` if given."""
    template = _ZH.get(text, text) if is_zh() else text
    if not kwargs:
        return template
    try:
        return template.format(**kwargs)
    except (KeyError, IndexError, ValueError):
        return template


def tr_reason(reason: str) -> str:
    """Best-effort translation for a dynamic gate/error reason."""
    if not is_zh() or not reason:
        return reason
    exact = _ZH.get(reason)
    if exact:
        return exact
    m = re.fullmatch(r"deletes: (.+)", reason)
    if m:
        return f"将删除：{m.group(1)}"
    m = re.fullmatch(r"sends: (.+)", reason)
    if m:
        return f"将发送：{m.group(1)}"
    m = re.fullmatch(r"risk ([0-9.]+) >= ([0-9.]+)", reason)
    if m:
        return f"风险值 {m.group(1)} ≥ {m.group(2)}"
    m = re.fullmatch(r"no usable risk score: (.+)", reason)
    if m:
        return f"无法获得有效的风险评分：{m.group(1)}"
    m = re.fullmatch(r"target is (.+)", reason)
    if m:
        return f"目标是{_role_text(m.group(1))}"
    m = re.fullmatch(r"the focused element.*", reason)
    if m:
        return "当前聚焦的元素"
    m = re.fullmatch(r"(button|text field|textfield|checkbox|radio button|menu item|link|search field|"
                     r"text area|popup button|tab|slider|switch) \"(.*)\"", reason, re.I)
    if m:
        return f"{_role_text(m.group(1))}“{m.group(2)}”"
    m = re.fullmatch(r"button in \"(.*)\"", reason, re.I)
    if m:
        return f"“{m.group(1)}”中的按钮"
    return reason


def _role_text(role: str) -> str:
    r = role.strip().lower()
    names = {
        "button": "按钮",
        "text field": "文本输入框",
        "textfield": "文本输入框",
        "search field": "搜索框",
        "text area": "文本区域",
        "textarea": "文本区域",
        "checkbox": "复选框",
        "check box": "复选框",
        "radio button": "单选按钮",
        "menu item": "菜单项",
        "menuitem": "菜单项",
        "menu button": "菜单按钮",
        "popup button": "弹出式按钮",
        "link": "链接",
        "tab": "标签页",
        "slider": "滑块",
        "switch": "开关",
        "image": "图像",
        "cell": "单元格",
        "row": "行",
        "element": "元素",
    }
    return names.get(r, r)


# Messages the brain sends to the app's overlay, History and dialogs.
_ZH: dict[str, str] = {
    # session.py: transcription / push to talk
    "No speech heard": "未听到语音",
    "Speech recognized. Task did not start.": "已识别语音，但任务未启动。",
    "Heard stop. Could not stop the task.": "听到了“停止”，但无法停止任务。",
    "Still transcribing, try again": "仍在转写，请稍后再试",
    "No audio: hold the talk keys": "没有音频：请按住说话快捷键",
    "Task exceeded its time limit": "任务超过时间限制",
    "Task failed: {error}": "任务失败：{error}",
    "No key for {name} speech to text. Add it in Settings > Models, or pick a speech model on this Mac in Settings > Voice. You can still type.": "缺少 {name} 语音转文字的密钥。请在“设置 > 模型”中添加，或在“设置 > 语音”中选择本机语音模型。你仍然可以打字输入。",
    "That was {seconds} s of speech; {name} transcribes at most {limit} s at a time. Nothing was sent. Say it in shorter parts, or type it.": "语音时长为 {seconds} 秒；{name} 单次最多转写 {limit} 秒。未发送任何内容。请分段说，或改用打字。",
    "That push to talk ran past {seconds} s, the most Freefall transcribes at a time. Nothing was sent. Say it in shorter parts, or type it.": "这次按住说话超过了 {seconds} 秒，即 Freefall 单次最多转写的时长。未发送任何内容。请分段说，或改用打字。",
    "On-device speech failed. Try typing.": "本机语音识别失败，请改用打字。",
    "Transcription failed ({reason}).": "语音转写失败（{reason}）。",
    "Speech service timed out. Try again.": "语音服务超时，请重试。",
    "Cannot reach the speech service.": "无法连接语音服务。",
    "Speech service connection failed.": "语音服务连接失败。",
    "Transcription failed. Try typing.": "语音转写失败，请改用打字。",
    "No key for {name}. Add it in Settings > Models, or set {env}.": "缺少 {name} 的密钥。请在“设置 > 模型”中添加，或设置 {env}。",
    "Task failed": "任务失败",
    "Task stopped": "任务已停止",
    "Task ended without verification": "任务已结束，但未经确认",
    "Model call failed ({model})": "模型调用失败（{model}）",
    "Model call failed ({model}): {reason}": "模型调用失败（{model}）：{reason}",
    "Task failed: {reason}": "任务失败：{reason}",
    "Stopped after {turns} turns without finishing": "已停止：完成前已用尽 {turns} 轮",
    "Stopped after {turns} turn without finishing": "已停止：完成前已用尽 {turns} 轮",
    "Stopped: the same actions kept repeating without progress": "已停止：相同操作反复执行且没有进展",
    "Not verified: {claim}": "未验证：{claim}",
    "not finished ({status}); {outcome}": "未完成（{status}）；{outcome}",
    "not finished ({status})": "未完成（{status}）",
    # insert
    "Private mode inserts only into the shared app; switch to it first": "隐私模式只能插入到共享的应用，请先切换到该应用",
    "Insert did not run": "插入操作未执行",
    # dispatch
    "The Demo model is scripted and runs in dry-run only. Switch to Dry-run, or pick a real model for Background or Drive.": "演示模型是脚本模型，只能在演练模式下运行。请切换到演练模式，或选择真实模型以使用后台或驾驶模式。",
    # instant commands / open links
    "no screen frame yet": "还没有屏幕画面",
    "No screen frame yet: Freefall needs Screen Recording to act.": "还没有屏幕画面：Freefall 需要“屏幕录制”权限才能操作。",
    "Point at what to click, then hold the talk keys and say “click”: the pointer is not over the screen Freefall sees.": "请把指针移到要点击的位置，然后按住说话快捷键说“点击”：当前指针不在 Freefall 看到的屏幕范围内。",
    "open address exceeds {limit} characters": "打开的地址超过 {limit} 个字符",
    "open_scheme_refused: use an HTTP or HTTPS link or a mailto draft": "open_scheme_refused：只支持 HTTP、HTTPS 链接和 mailto 草稿",
    "open_invalid_url: check the address and encode spaces as %20": "open_invalid_url：请检查地址，空格需编码为 %20",
    "No screen frame yet: Freefall needs Screen Recording to act.": "还没有屏幕画面：Freefall 需要“屏幕录制”权限才能操作。",
    "unknown instant command {kind!r}": "未知的即时指令 {kind!r}",
    "open_scheme_refused": "只支持 HTTP、HTTPS 链接和 mailto 草稿",
    "open_invalid_url": "请检查链接或邮件地址",
    "open_not_found": "找不到该名称的应用或文件夹",
    "off_target_app": "此会话只在其目标应用内操作",
    "stale_target": "屏幕已变化，请重试",
    "mode_unavailable": "当前模式不可用",
    "guide_mode": "引导模式不会实际操作；请切换到后台或驾驶模式来执行",
    "blocked by the safety gate": "被安全门拦截",
    "stopped": "已停止",
    "only HTTP, HTTPS and mailto drafts are supported": "只支持 HTTP、HTTPS 链接和 mailto 草稿",
    "check the link or mail address": "请检查链接或邮件地址",
    "no app or folder by that name": "找不到该名称的应用或文件夹",
    "this session only acts in its target app": "此会话只在其目标应用内操作",
    "the screen changed; try again": "屏幕已变化，请重试",
    "that mode is not available": "当前模式不可用",
    "Guide mode never acts; switch to Background or Drive to run it": "引导模式不会实际操作；请切换到后台或驾驶模式来执行",
    "“{title}” did not run: {why}": "“{title}”未执行：{why}",
    "instant: {confirmed}": "即时：{confirmed}",
    # safety gate reasons
    "dangerous shell text": "危险的 shell 文本",
    "multiline text presses Return": "多行文本会按下回车",
    "deletes: {combo}": "将删除：{combo}",
    "sends: {combo}": "将发送：{combo}",
    "the focused element is unknown": "当前聚焦的元素未知",
    "the focused element": "当前聚焦的元素",
    "the target app": "目标应用",
    "a key or mouse button is held (fast path withdrawn)": "有按键或鼠标按钮被按住（已撤回快速通道）",
    " (confirmations off)": "（已关闭确认）",
    " (confirmed by user)": "（用户已确认）",
    " (not confirmed)": "（未确认）",
    # common Task status words
    "done": "已完成",
    "stopped": "已停止",
    "active": "进行中",
    "queued": "排队中",
    "error": "错误",
    "asked": "已提问",
    "max_turns": "达到轮数上限",
    "timeout": "超时",
    "unverified": "未验证",
    "stuck": "卡住",
}

# Prompt instruction when the app UI is Chinese: keep command words English,
# but write user-visible text in Simplified Chinese.
ZH_REPLY_PROMPT = (
    "\nThe user interface is in Simplified Chinese. Write every user-visible text — say, done, "
    "answer, note, label, task titles and summaries — in Simplified Chinese (unless the user "
    "writes in another language). Command words and command syntax above stay in English exactly as listed.\n"
)
