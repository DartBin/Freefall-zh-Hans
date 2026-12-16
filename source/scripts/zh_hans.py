#!/usr/bin/env python3
"""Generate the Simplified Chinese localization tables for Freefall.app.

    python3 scripts/zh_hans.py

Source of truth for the 汉化包 translations. Writes:
  app/Resources/zh-Hans.lproj/Localizable.strings
  app/Resources/zh-Hans.lproj/InfoPlist.strings

Keys are the exact English source strings (static SwiftUI literals and the
format strings passed to L(...)). Run with --check to list UI literals that
have no translation yet.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "app" / "Resources" / "zh-Hans.lproj"

# Keep this file valid UTF-8 and easy to extend: English source -> 简体中文.
# Format placeholders must match the English key exactly (%@, %d, %lld, %.1f).
UI: dict[str, str] = {
    # ── Popover ────────────────────────────────────────────────────────────
    "Not connected": "未连接",
    "Connecting": "连接中",
    "Not reachable": "无法连接",
    "Ready": "就绪",
    "Retry": "重试",
    "Other models": "其他模型",
    "Settings": "设置",
    "Stop listening": "停止聆听",
    "Talk": "说话",
    "Talk: hold %@": "说话：按住 %@",
    "Ask Freefall to do something": "让 Freefall 做点什么",
    "Hold": "按住",
    "to talk from any app": "即可在任意应用中说话",
    "Instant: “scroll down”": "即时指令：“scroll down”（向下滚动）",
    "Instant commands need no model: %@": "即时指令无需模型：%@",
    "Talk shortcut: hold %@, from any app": "说话快捷键：在任意应用中按住 %@",
    "OK": "确定",
    "Change": "更改",
    "Download…": "下载…",
    "Later": "稍后",
    "Live": "实时",
    "Listening and watching": "正在聆听并观察",
    "Talk while it watches and acts": "它边看边操作，你直接说话",
    "Live mode": "实时模式",
    "The Demo model always runs as a dry run (or Guide): it plans and clicks nothing.": "演示模型始终以演练（或引导）模式运行：只规划，不点击任何东西。",
    "Answer": "回答",
    "Dismiss": "关闭",
    "Copy": "复制",
    "Insert": "插入",
    "Types the answer into the field you were in, through the safety checks, in the current mode.": "在当前模式下，通过安全检查后把回答输入到你之前的输入框。",
    "Now": "立即",
    "Stop": "停止",
    "Stop task": "停止任务",
    "in %d s": "%d 秒后",
    "%.1f s": "%.1f 秒",
    "Recent": "最近",
    "See all": "查看全部",
    "Nothing yet. Ask for something above.": "还没有记录。在上方提个请求试试。",
    "History": "历史",
    "Quit": "退出",
    "%d m": "%d 分钟",
    "%d h": "%d 小时",

    # ── Onboarding ─────────────────────────────────────────────────────────
    "Pick your agent": "选择你的智能体",
    "It plans every step. Use an account already on this Mac, or set one up.": "它负责规划每一步。可以使用这台 Mac 上已登录的账号，也可以新建一个。",
    "What is sent, and to whom": "发送什么，发送给谁",
    "Nothing leaves your Mac until you agree.": "在你同意之前，任何内容都不会离开你的 Mac。",
    "All allowed": "已全部允许",
    "Freefall can see, hear and act. Nothing more to do here.": "Freefall 已能看、能听、能操作。这里没有其他需要做的了。",
    "Let Freefall see, hear and act": "让 Freefall 能看、能听、能操作",
    "Allowed ones fold away. Each button opens the right page in System Settings.": "已允许的项目会收起。每个按钮都会打开系统设置中对应的页面。",
    "Talk to it": "和它说话",
    "Pick a speech model to keep your voice on this Mac. Answers appear written on screen.": "选择一个语音模型，让语音留在这台 Mac 上。回答会以文字显示在屏幕上。",
    "Try it safely": "安全地试一试",
    "Optional. A practice app, right here; nothing on your Mac is touched.": "可选。这里有一个练习应用，不会触碰你 Mac 上的任何内容。",
    "I understand": "我明白了",
    "Done": "完成",
    "Continue": "继续",
    "Agrees to what is sent and to whom, then goes on. Nothing is sent before this.": "同意发送的内容和接收方，然后继续。在此之前不会发送任何内容。",
    "Finishes setup. You can change all of this in Settings.": "完成设置。之后可以在“设置”中修改这些选项。",
    "Goes to Voice": "前往“语音”",
    "Goes to %@": "前往“%@”",
    "Goes to the next step": "前往下一步",
    "All three steps done. Practice, optional.": "三个步骤全部完成。练习为可选项。",
    "Step %d of %d: %@": "第 %d 步，共 %d 步：%@",
    ", what is sent": "，发送内容",
    "Back": "返回",
    "Goes to the previous step. Esc also goes back.": "返回上一步。按 Esc 也可以返回。",
    "Skip": "跳过",
    "Keeps the defaults and goes to %@": "保留默认设置并前往“%@”",
    "Keeps the defaults and finishes setup": "保留默认设置并完成设置",
    "%d of 3 allowed": "已允许 %d / 3 项",
    "Agree to what is sent first": "请先同意发送内容",
    "Share": "共享",
    "Whole screen": "整个屏幕",
    "Private mode: one app": "隐私模式：单个应用",
    "App to share": "要共享的应用",
    "Pick an app": "选择应用",
    "App to share in Private mode": "隐私模式下要共享的应用",
    "Only this app's windows are sent. The rest is blacked out.": "只发送这个应用的窗口，其余内容会被涂黑。",
    "Accessibility": "辅助功能",
    "Press buttons and type for you. Stops the moment you touch the mouse.": "替你按按钮、输入文字。你一碰鼠标就会立刻停止。",
    "Screen Recording": "屏幕录制",
    "See your screen, so it knows where to click.": "看到你的屏幕，才能知道该点哪里。",
    "Microphone": "麦克风",
    "Hear you while you hold the talk keys.": "在你按住说话快捷键时听到你说话。",
    "Not now? Continue, and turn them on later in Settings > Privacy. If macOS asks to quit and reopen, setup comes back here.": "现在不想开？可以继续，稍后在“设置 > 隐私”中开启。如果 macOS 要求退出并重新打开，设置向导会回到这里。",
    "Allowed": "已允许",
    "%@: allowed": "%@：已允许",
    "Next": "下一步",
    "Not yet": "尚未允许",
    "%@: not allowed yet": "%@：尚未允许",
    "Allow": "允许",
    "Open Settings": "打开设置",
    "Allow %@": "允许%@",
    "Open System Settings for %@": "打开“%@”的系统设置",
    "macOS asks you once": "macOS 只会询问一次",
    "Opens Privacy & Security > %@. Turn on Freefall there.": "打开“隐私与安全性 > %@”，并在那里开启 Freefall。",
    "Turn on Freefall in Privacy & Security > Microphone.": "请在“隐私与安全性 > 麦克风”中开启 Freefall。",
    "Your Mac restricts microphone access.": "你的 Mac 限制了麦克风访问。",
    "Show me": "演示给我看",
    "Run again": "再运行一次",
    "Freefall searches a practice directory in the picture above. Nothing on your Mac is touched.": "Freefall 会在上方图片中的练习目录里搜索，不会触碰你 Mac 上的任何内容。",
    "Practice: %@": "练习：%@",
    "Or try a dry run on your own screen": "或者在你自己的屏幕上试一次演练",
    "Or try “%@” on your screen": "或者在你的屏幕上试试“%@”",
    "Try a dry run on your own screen": "在你自己的屏幕上试一次演练",
    "Try %@ on your screen": "在你的屏幕上试试 %@",
    "Dry run: Freefall looks and plans on your real screen, and clicks nothing. Uses the model you picked.": "演练：Freefall 会在你真实的屏幕上观察并规划，不会点击任何东西。使用你选择的模型。",
    "Mode": "模式",
    "Background: acts for you": "后台：替你操作",
    "Guide: points, you click": "引导：只指路，你来点",
    "Press Esc twice to stop everything, any time.": "随时按两次 Esc 可停止一切。",
    "Press Escape twice to stop everything, any time.": "随时按两次 Escape 可停止一切。",
    "It asks first before sends, deletes, purchases, payments and passwords.": "发送、删除、购买、付款和输入密码前都会先征求你的同意。",
    "Asking first is off. Turn it on in Settings > Safety.": "“先询问”已关闭。可在“设置 > 安全”中开启。",
    "Open Freefall at login": "登录时打开 Freefall",
    "Starts Freefall when you log in": "登录时启动 Freefall",
    "Remember my recent tasks": "记住我最近的任务",
    "Kept on this Mac. A short summary goes with each request.": "只保存在这台 Mac 上。每次请求都会附带一段简短摘要。",
    "Memory of your recent tasks and stated preferences": "记住最近的任务和你表达过的偏好",
    "Open Freefall any time from its menu-bar icon, or open the app again from Finder.": "随时可以从菜单栏图标打开 Freefall，或者在访达中再次打开本应用。",
    "opens Freefall from any app, even when its menu-bar icon is hidden.": "可在任意应用中打开 Freefall，即使菜单栏图标被隐藏也能打开。",
    "Press %@ to open Freefall from any app, even when its menu-bar icon is hidden.": "按 %@ 可在任意应用中打开 Freefall，即使菜单栏图标被隐藏也能打开。",
    "Planning on your screen": "正在你的屏幕上规划",
    "Ran instantly. Dry run, nothing moved.": "已即时执行。这是演练，未移动任何东西。",
    "Planned %d step%@. Nothing was clicked.": "已规划 %d 步%@。未点击任何东西。",
    "Found one result: Jev Lindqvist.": "找到一个结果：Jev Lindqvist。",
    "One app": "单个应用",
    "Watch it search a practice app.": "看它在练习应用中搜索。",
    "You said: search the directory for Jev.": "你说：在通讯录里搜索 Jev。",
    "Clicking the search field": "正在点击搜索框",
    "Typing Jev": "正在输入 Jev",
    "Pressing Search": "正在按“搜索”",
    "Done. Your pointer never moved.": "完成。你的指针一步都没动。",
    "Practice: Directory": "练习：通讯录",
    "Search people": "搜索联系人",
    "Search": "搜索",
    "Results for Jev: Jev Lindqvist": "Jev 的搜索结果：Jev Lindqvist",
    "No search yet": "尚未搜索",
    "“Search the directory for Jev”": "“在通讯录里搜索 Jev”",
    "Only %@": "仅 %@",
    "Your screen": "你的屏幕",
    "This Mac only": "仅本机",
    "Act": "操作",
    "See": "看",
    "Hear": "听",

    # ── Agent step ─────────────────────────────────────────────────────────
    "Data stays on this Mac": "数据留在这台 Mac 上",
    "Data goes to %@": "数据会发送给 %@",
    "Demo runs on this Mac and never acts. It shows a plan and where it would act. Pick a real model to get work done.": "演示模型在本机运行，不会实际操作。它只展示计划和将要操作的位置。要真正完成任务，请选择真实模型。",
    "Demo model": "演示模型",
    "Just looking? Use the Demo model": "只是看看？使用演示模型",
    "A scripted model with no key and no network, for a first look": "无需密钥、无需联网的脚本模型，适合初次体验",
    "Signed in on this Mac": "已在这台 Mac 上登录",
    "Check again": "重新检查",
    "Asks the Codex, Claude and Antigravity command line tools again whether they are signed in": "重新询问 Codex、Claude 和 Antigravity 命令行工具是否已登录",
    "Looking for agents signed in on this Mac": "正在查找已在这台 Mac 上登录的智能体",
    "No signed-in agent found on this Mac. Set one up below.": "没有找到已在这台 Mac 上登录的智能体。请在下方设置一个。",
    "Freefall only asks each tool whether it is signed in. It never opens their sign-in files.": "Freefall 只询问每个工具是否已登录，绝不会打开它们的登录文件。",
    "Selected": "已选择",
    "%@: selected": "%@：已选择",
    "Configure manually": "手动配置",
    "An API key, kept in the Keychain, or a model running on this Mac": "保存在钥匙串中的 API 密钥，或在本机运行的模型",
    "Open": "打开",
    "Closed": "已收起",
    "Provider": "提供商",
    "Ollama on this Mac. No key, no cloud. Install Ollama and pull the model once; Freefall never downloads it for you.": "本机上的 Ollama。无需密钥，不上云。请先安装 Ollama 并拉取一次模型；Freefall 不会替你下载。",
    "ChatGPT plan: %@": "ChatGPT 套餐：%@",
    "Key saved, not verified": "密钥已保存，未验证",
    "Key saved in Keychain": "密钥已保存在钥匙串",
    "Replace": "更换",
    "Replace key": "更换密钥",
    "Paste a new %@ key": "粘贴新的 %@ 密钥",
    "Paste your %@ key": "粘贴你的 %@ 密钥",
    "%@ API key": "%@ API 密钥",
    "Checked with %@, then saved to the login Keychain, never to a file. Return does this.": "先向 %@ 验证，再保存到登录钥匙串，绝不写入文件。按回车即可执行。",
    "Checking": "检查中",
    "Check and save": "检查并保存",
    "Check and save key": "检查并保存密钥",
    "Asks %@ whether the key works (a free request, no screenshot), then saves it to the login Keychain": "询问 %@ 该密钥是否可用（免费请求，不发送截图），然后保存到登录钥匙串",
    "Save without checking": "不检查直接保存",
    "Saves the key to the login Keychain without asking %@": "不询问 %@，直接把密钥保存到登录钥匙串",
    "Could not save to Keychain. Try again.": "无法保存到钥匙串。请重试。",
    "Get one at %@. Kept as %@ in your login Keychain.": "可在 %@ 获取。将以 %@ 的名称保存在登录钥匙串中。",
    "Model": "模型",
    "Model name": "模型名称",
    "The model id for %@. The default is fine.": "%@ 的模型 ID。使用默认值即可。",

    # ── Voice step ─────────────────────────────────────────────────────────
    "Hold %@ to talk, in any app. Change it in Settings > Shortcuts.": "在任意应用中按住 %@ 说话。可在“设置 > 快捷键”中更改。",
    "Also speak replies": "同时朗读回答",
    "Off by default. Answers are always written on screen; this reads them out loud too.": "默认关闭。回答始终会显示在屏幕上；开启后会同时朗读出来。",
    "Turns spoken replies on or off. Answers stay written on screen either way.": "开启或关闭语音回答。无论是否开启，回答都会显示在屏幕上。",
    "Reply voice": "回答语音",
    "On this Mac": "本机",
    "OpenAI": "OpenAI",
    "Play a test reply": "播放测试回答",
    "Speaks one sample line in the chosen voice. No microphone needed.": "用所选语音朗读一段示例，不需要麦克风。",
    "Spoken on this Mac. Nothing leaves it.": "在本机朗读。任何内容都不会离开这台 Mac。",
    "Each reply's text goes to OpenAI.": "每条回答的文本都会发送给 OpenAI。",
    "Needs an OpenAI key. Until then it speaks on this Mac.": "需要 OpenAI 密钥。在此之前会在本机朗读。",
    "Speech to text": "语音转文字",
    "On-device speech needs Python 3.12 or 3.13 in this brain. You can still use the cloud, or set it up later in Settings > Voice.": "端侧语音需要此大脑使用 Python 3.12 或 3.13。你仍然可以使用云端，也可以稍后在“设置 > 语音”中配置。",
    "On-device speech is not part of this brain. Freefall.dmg includes it. You can still use the cloud.": "此大脑未包含端侧语音功能。Freefall.dmg 中已包含。你仍然可以使用云端。",
    "Nothing downloads until you pick a model. You can continue without one and pick it later in Settings > Voice.": "在你选择模型之前不会下载任何内容。可以先跳过，稍后在“设置 > 语音”中选择。",
    "Your voice stays on this Mac. The text of what you say still goes to your model.": "你的语音留在这台 Mac 上。你所说的文字内容仍会发送给你选择的模型。",
    "Recommended · %@": "推荐 · %@",
    "Downloading %d%%": "正在下载 %d%%",
    "Download": "下载",
    "Try again": "重试",
    "Download %@": "下载 %@",
    "Downloads %@ once from Hugging Face, checks every file, then keeps your voice on this Mac": "从 Hugging Face 下载一次 %@，校验每个文件，然后让你的语音留在这台 Mac 上",
    "Cancel": "取消",
    "Cancel download": "取消下载",
    "Stops the %@ download. Nothing half-downloaded is kept.": "停止下载 %@，不会保留未完成的文件。",
    "In use": "使用中",
    "%@: in use": "%@：使用中",
    "Use": "使用",
    "Use %@": "使用 %@",
    "Already on this Mac. Turns your speech into text here.": "已在这台 Mac 上。在本机把语音转成文字。",
    "Cloud": "云端",
    "No download. Your voice goes with your request, to the companies you agreed to.": "无需下载。你的语音会随请求发送给你已同意的公司。",
    "Cloud speech to text: in use": "云端语音转文字：使用中",
    "Use cloud speech to text": "使用云端语音转文字",
    "Sends your voice with your request instead of keeping it on this Mac": "语音会随请求发送，而不是保留在这台 Mac 上",
    "Download progress": "下载进度",
    "%d percent": "%d%%",
}

# ── Additional app / core / overlay strings ─────────────────────────────
UI.update({
    # Providers / languages
    "Demo": "演示", "Local": "本地", "ChatGPT plan": "ChatGPT 套餐",
    "One key for many models: openrouter.ai/keys": "一个密钥即可使用多种模型：openrouter.ai/keys",
    "Runs on this Mac with Ollama, no key needed": "在这台 Mac 上通过 Ollama 运行，无需密钥",
    "Uses your own Codex CLI (codex login), no API key": "使用你自己的 Codex CLI（codex login），无需 API 密钥",
    "A scripted model for a first look: no key, no network": "用于初次体验的脚本模型：无需密钥，无需联网",
    "Detect automatically": "自动检测", "English": "英语", "Spanish": "西班牙语", "French": "法语",
    "German": "德语", "Portuguese (Brazil)": "葡萄牙语（巴西）", "Arabic": "阿拉伯语", "Hindi": "印地语",
    "Chinese": "中文", "Japanese": "日语", "Korean": "韩语", "Russian": "俄语",

    # Onboarding core
    "Agent": "智能体", "What is sent": "发送内容", "Permissions": "权限", "Voice": "语音",
    "Practice": "练习", "Practice, optional": "练习（可选）", "Step %d of %d": "第 %d 步，共 %d 步",
    "What is sent, and to whom": "发送什么，发送给谁",

    # ModelChoice / AgentAccounts / ChatGPTPlan / KeyCheck
    "This is the Demo model. It is a scripted demo: it shows a plan and where it would act, but it never clicks or types. Pick a real model to get work done.": "这是演示模型。它是一个脚本演示：会展示计划和将要操作的位置，但绝不会点击或输入。请选择真实模型来完成任务。",
    "%@ needs a key before it can work.": "%@ 需要密钥才能工作。",
    "Use my ChatGPT plan": "使用我的 ChatGPT 套餐",
    "You are signed in to ChatGPT in the Codex CLI, so Freefall can use that plan with no API key.": "你已在 Codex CLI 中登录 ChatGPT，因此 Freefall 无需 API 密钥即可使用该套餐。",
    "Use %@": "使用 %@", "Your %@ key is already saved.": "你的 %@ 密钥已保存。",
    "Pick a real model": "选择真实模型",
    "Paste it in Settings > Models, or pick another model.": "请在“设置 > 模型”中粘贴，或选择其他模型。",
    "Your ChatGPT plan through the Codex CLI. No API key.": "通过 Codex CLI 使用你的 ChatGPT 套餐。无需 API 密钥。",
    "Anthropic lets only its own apps use a Claude plan. Add an Anthropic API key instead.": "Anthropic 只允许自家应用使用 Claude 套餐。请改用 Anthropic API 密钥。",
    "Freefall cannot use Antigravity yet. A Gemini API key works today.": "Freefall 目前还不能使用 Antigravity。现在可以使用 Gemini API 密钥。",
    "Use ChatGPT": "使用 ChatGPT", "Add Anthropic key": "添加 Anthropic 密钥", "Add Gemini key": "添加 Gemini 密钥",
    "Plans with your ChatGPT plan through the Codex CLI you signed in with. No API key; Freefall only runs the CLI and never reads your Codex sign-in.": "通过你已登录的 Codex CLI 使用 ChatGPT 套餐，无需 API 密钥；Freefall 只运行该命令行工具，绝不会读取你的 Codex 登录信息。",
    "Checking for the Codex CLI": "正在查找 Codex CLI",
    "Codex CLI not found. Install it, then run codex login in Terminal.": "未找到 Codex CLI。请先安装，然后在终端运行 codex login。",
    "Codex CLI found, signed in with ChatGPT.": "已找到 Codex CLI，并已使用 ChatGPT 登录。",
    "Codex is signed in with an API key, not a ChatGPT plan. Run codex login and pick ChatGPT.": "Codex 当前使用 API 密钥登录，而不是 ChatGPT 套餐。请运行 codex login 并选择 ChatGPT。",
    "Codex CLI found but not signed in. Run codex login in Terminal.": "已找到 Codex CLI，但尚未登录。请在终端运行 codex login。",
    "Codex CLI found; could not tell if it is signed in.": "已找到 Codex CLI，但无法判断是否已登录。",
    "Key checked and saved in the Keychain.": "密钥已验证并保存在钥匙串中。",
    "Key accepted and saved, but the company says it is over its limit or out of credit.": "密钥已被接受并保存，但服务商表示已超出限额或余额不足。",
    "The company refused this key. Check it and paste it again.": "服务商拒绝了此密钥。请检查后重新粘贴。",
    "Could not check the key (no connection?). Save it anyway, or try again.": "无法验证密钥（可能没有网络连接？）。可以仍然保存，或重试。",
    "Saved in the Keychain, not verified: your custom base URL could not confirm the key.": "已保存到钥匙串，但未验证：你的自定义 Base URL 无法确认该密钥。",

    # BrainLaunch
    "Using the brain already running at %@.": "正在使用已在 %@ 运行的大脑。",
    "Your %@ key is saved in Freefall, but this brain was started outside the app and uses its own environment (%@).": "你的 %@ 密钥已保存在 Freefall 中，但这个大脑是在应用外启动的，使用它自己的环境（%@）。",
    "Freefall could not find its brain. In the Freefall folder, run: make app": "Freefall 找不到它的大脑。请在 Freefall 文件夹中运行：make app",
    "Freefall's built-in brain is damaged. Download Freefall again and replace the app.": "Freefall 内置的大脑已损坏。请重新下载 Freefall 并替换应用。",
    "The brain's Python setup is incomplete. In the Freefall folder, run: make app": "大脑的 Python 环境不完整。请在 Freefall 文件夹中运行：make app",
    "Port %d is taken by another program. Quit it, or change the brain URL in Settings.": "端口 %d 已被其他程序占用。请退出该程序，或在设置中更改大脑 URL。",
    "The folder ~/.freefall is shared with other users. Run: chmod 700 ~/.freefall": "文件夹 ~/.freefall 与其他用户共享。请运行：chmod 700 ~/.freefall",
    "The brain needs Python 3.11 or newer. Run: make app": "大脑需要 Python 3.11 或更高版本。请运行：make app",
    "The brain stopped: %@": "大脑已停止：%@",
    "The brain did not start. See ~/Library/Logs/Freefall/brain.log": "大脑未能启动。请查看 ~/Library/Logs/Freefall/brain.log",

    # Disclosure
    "%@ (%@ model)": "%@（%@ 模型）",
    "the Ollama server at %@": "位于 %@ 的 Ollama 服务器",
    "Freefall reads your screen, your voice and the text of the app you are using on this Mac only, while it is running.": "Freefall 运行时，只在这台 Mac 上读取你的屏幕、你的语音以及你正在使用的应用的文字。",
    "Freefall sends your screen and the text of the app you are using to %@, while it is running. Your voice stays on this Mac.": "Freefall 运行时会把你的屏幕和你正在使用的应用的文字发送给 %@。你的语音留在这台 Mac 上。",
    "Freefall sends your screen, your voice and the text of the app you are using to %@, while it is running.": "Freefall 运行时会把你的屏幕、你的语音以及你正在使用的应用的文字发送给 %@。",
    "; your voice stays on this Mac": "；你的语音留在这台 Mac 上",
    "Notes for one app stay on this Mac: the model you picked runs here.": "单个应用的备注只留在这台 Mac 上：你选择的模型在本机运行。",
    "Notes for one app go to %@ with requests while that app is the one Freefall works in or the one in front.": "当 Freefall 在某个应用中工作或该应用在最前面时，该应用的备注会随请求发送给 %@。",
    "Memory is on: your requests also carry a short list of your recent tasks and stated preferences, kept only on this Mac in ~/.freefall.": "记忆已开启：你的请求还会附带最近任务和你表达过的偏好摘要，只保存在这台 Mac 的 ~/.freefall 中。",
    "Memory is on: your recent tasks and stated preferences stay on this Mac in ~/.freefall.": "记忆已开启：你最近的任务和表达过的偏好只保存在这台 Mac 的 ~/.freefall 中。",
    "New since you last agreed: %@.": "自你上次同意以来新增：%@。",
    "Private mode sends only the windows of one app you pick.": "隐私模式只发送你选择的单个应用的窗口。",
    "Private: no app picked": "隐私：未选择应用", "Stays on this Mac": "留在这台 Mac 上",
    "Screen": "屏幕", "Shared with %@ when you ask": "在你请求时共享给 %@",
    "Your screen, voice and app text stay on this Mac": "你的屏幕、语音和应用文字都留在这台 Mac 上",
    "Sending your screen and app text to %@%@": "正在把你的屏幕和应用文字发送给 %@%@",
    "Shared with %@ when you ask: your screen and app text%@": "在你请求时共享给 %@：你的屏幕和应用文字%@",
    "Sending your screen, voice and app text to %@": "正在把你的屏幕、语音和应用文字发送给 %@",
    "Shared with %@ when you ask: your screen, voice and app text": "在你请求时共享给 %@：你的屏幕、语音和应用文字",
    "Private mode: pick an app to share in Settings": "隐私模式：请在设置中选择要共享的应用",
    "Private: only %@, and it stays on this Mac": "隐私：仅 %@，且留在这台 Mac 上",
    "Private: sending only %@ to %@%@": "隐私：只把 %@ 发送给 %@%@",
    "Private: %@ only, shared with %@ when you ask%@": "隐私：仅 %@，在你请求时共享给 %@%@",

    # Shortcuts / CommandBox / Companion / Safety / Speech
    "Control": "Control", "Option": "Option", "Shift": "Shift", "Command": "Command",
    "Key %d": "按键 %d", "Space": "空格", "Return": "回车", "Tab": "制表符", "Delete": "删除",
    "Fwd Delete": "前向删除", "Page Up": "向上翻页", "Page Down": "向下翻页",
    "Your talk shortcut is now %@. macOS uses %@ to switch the keyboard input source on this Mac. Change it in Settings > Shortcuts.": "你的说话快捷键现在是 %@。macOS 使用 %@ 在这台 Mac 上切换键盘输入源。可在“设置 > 快捷键”中更改。",
    "%@ also switches the keyboard input source on this Mac. Pick another shortcut, for example %@.": "%@ 也会在这台 Mac 上切换键盘输入源。请选择其他快捷键，例如 %@。",
    "Esc is kept for stopping: Esc twice always stops everything.": "Esc 保留用于停止：按两次 Esc 始终会停止一切。",
    "Talk and stop need different shortcuts.": "说话和停止需要使用不同的快捷键。",
    "Add ⌃, ⌥ or ⌘ so normal typing never triggers it.": "请加上 ⌃、⌥ 或 ⌘，以免正常打字时触发。",
    "%@ is used by macOS for %@.": "%@ 已被 macOS 用于%@。",
    "%@ is already a Freefall shortcut. Each one needs its own keys.": "%@ 已是 Freefall 的快捷键，每个快捷键都需要各自独立的按键。",
    "%@ is already used by another app. Pick another shortcut.": "%@ 已被其他应用使用，请选择其他快捷键。",
    "%@ is already used by another app. %@": "%@ 已被其他应用使用。%@",
    "%@ is your talk shortcut, so it cannot also open the command box. %@": "%@ 是你的说话快捷键，不能再用来打开命令框。%@",
    "%@ is your stop shortcut, so it cannot also open the command box. %@": "%@ 是你的停止快捷键，不能再用来打开命令框。%@",
    "%@ switches the keyboard input source on this Mac. %@": "%@ 会在这台 Mac 上切换键盘输入源。%@",
    "Pick another in Settings > Shortcuts > Open the command box.": "请在“设置 > 快捷键 > 打开命令框”中选择其他快捷键。",
    "System default": "系统默认", "Not connected, using the system default": "未连接，使用系统默认",
    "Sensitive": "灵敏", "Standard": "标准", "Assistive": "辅助",
    "The smallest pointer move stops a task.": "指针只要有最轻微的移动就会停止任务。",
    "A short pointer move stops a task.": "指针短暂移动就会停止任务。",
    "For gamepad, head and other assistive pointers: drift is ignored, a deliberate move still stops a task.": "适用于手柄、头部追踪等辅助指针：忽略漂移，有意的移动仍会停止任务。",
    "The speech model could not be installed.": "无法安装语音模型。",
    "The speech model could not be removed.": "无法移除语音模型。",
    "The download stopped. Try again.": "下载已停止，请重试。",
    "%@ (on this Mac)": "%@（本机）",

    # UpdateCheck / UpdateInstall / UpdateController
    "Freefall could not read the update check's answer. Try again later.": "Freefall 无法读取更新检查结果，请稍后再试。",
    "Freefall is up to date.": "Freefall 已是最新版本。",
    "This build cannot verify updates.": "此版本无法验证更新。",
    "There is no build for this Mac.": "没有适用于这台 Mac 的安装包。",
    "The update would not be newer than %@, so it was refused.": "该更新不比当前版本 %@ 新，因此被拒绝。",
    "Stop the current task first. Freefall restarts to install the update.": "请先停止当前任务。Freefall 需要重启才能安装更新。",
    "The update check did not finish. Try again later.": "更新检查未完成，请稍后再试。",
    "The download did not finish. Try again later.": "下载未完成，请稍后再试。",
    "This build is not notarized. Freefall checked the signed update manifest and the download's SHA-256 instead. After the restart, macOS will ask you to allow Screen Recording, Accessibility and Microphone again.": "此版本未经过公证。Freefall 改为校验了签名的更新清单和下载文件的 SHA-256。重启后，macOS 会再次要求你允许“屏幕录制”“辅助功能”和“麦克风”。",
    "Your installed Freefall's signature does not verify; reinstall from the releases page.": "已安装的 Freefall 签名验证失败；请从发布页面重新安装。",
    "The downloaded app's code signature is broken, so it was not installed.": "下载的应用代码签名已损坏，因此未安装。",
    "The downloaded app is signed by a different developer (%@), so it was not installed.": "下载的应用由其他开发者签名（%@），因此未安装。",
    "The signed manifest names another developer (%@), so the update was not installed.": "签名清单指定了其他开发者（%@），因此更新未安装。",
    "The downloaded disk image could not be opened (hdiutil %d).": "无法打开下载的磁盘映像（hdiutil %d）。",
    "The disk image has no Freefall.app, so nothing was installed.": "磁盘映像中没有 Freefall.app，因此未安装任何内容。",
    "The disk image's Freefall.app is a link or a file, not an app, so nothing was installed.": "磁盘映像中的 Freefall.app 是链接或普通文件，不是应用，因此未安装任何内容。",
    "Could not copy the new version next to Freefall: %@": "无法将新版本复制到 Freefall 旁边：%@",
    "The downloaded app is not Freefall (%@), so it was not installed.": "下载的应用不是 Freefall（%@），因此未安装。",
    "The downloaded app is version %@, not %@, so it was not installed.": "下载的应用版本是 %@，而不是 %@，因此未安装。",
    "The update would go back to an older version, so it was not installed.": "该更新会退回到旧版本，因此未安装。",
    "Could not replace Freefall (%@). Nothing was changed.": "无法替换 Freefall（%@）。未做任何更改。",
    "The previous version is no longer on this Mac.": "这台 Mac 上已没有上一个版本。",
    "Could not go back (%@). Nothing was changed.": "无法回退（%@）。未做任何更改。",
    "none": "无", "no bundle id": "无 Bundle ID",
    "Check for Updates…": "检查更新…", "Checking for Updates…": "正在检查更新…",
    "Download Freefall %@…": "下载 Freefall %@…",
    "Downloading Freefall %@… %d%%": "正在下载 Freefall %@… %d%%",
    "Restart to Install Freefall %@…": "重启以安装 Freefall %@…",
    "Installing…": "正在安装…",
    "Freefall %@ is available (you have %@).": "Freefall %@ 已发布（当前版本 %@）。",
    "Freefall %@ is available (you have %@). Download?": "Freefall %@ 已发布（当前版本 %@）。要下载吗？",
    "%@ from GitHub. Freefall checks its signature before anything is installed.": "来自 GitHub，大小 %@。安装前 Freefall 会校验签名。",
    "Release notes": "更新说明",
    "Freefall %@ is downloaded and verified. Freefall quits and opens again.": "Freefall %@ 已下载并验证。Freefall 将退出并重新打开。",
    "Ready. Restart and install?": "准备就绪。要重启并安装吗？", "Restart": "重启",
    "macOS is running Freefall from a temporary copy. Move Freefall to Applications, open it from there, then check again.": "macOS 正在从临时副本运行 Freefall。请将 Freefall 移到“应用程序”，从那里打开后再检查更新。",
    "Go back to Freefall %@?": "要回退到 Freefall %@ 吗？",
    "Freefall %@'s brain did not start twice in a row. Going back restores the version you had before the update.": "Freefall %@ 的大脑连续两次启动失败。回退会恢复更新前的版本。",
    "Go back to %@": "回退到 %@", "Keep %@": "保留 %@", "Go back to Freefall %@…": "回退到 Freefall %@…",
    "Freefall could not update": "Freefall 无法更新", "View releases": "查看发布页",

    # AppState / Step words / draw words
    "Hi, I'm Freefall. Hold the talk keys and tell me what to do.": "你好，我是 Freefall。按住说话快捷键告诉我该做什么。",
    "%@ needs a key. Paste it in Settings > Models.": "%@ 需要密钥。请在“设置 > 模型”中粘贴。",
    "Enter a valid ws:// or wss:// address in Settings > Brain.": "请在“设置 > 大脑”中输入有效的 ws:// 或 wss:// 地址。",
    "Starting the brain": "正在启动大脑",
    "No brain to talk to: Live is off": "没有可连接的大脑：实时模式已关闭",
    "Find the most obvious button on screen and say what it does. Dry run: do not change anything.": "找到屏幕上最明显的一个按钮并说明它的作用。这是演练：不要更改任何内容。",
    "The dry run stopped before it finished.": "演练在完成前停止了。",
    "Voice stays on this Mac: Live is off": "语音留在这台 Mac 上：实时模式已关闭",
    "Microphone unavailable": "麦克风不可用", "Starting": "正在启动",
    "Copied": "已复制", "Could not copy": "无法复制",
    "Not connected to the brain.": "未连接到大脑。",
    "Inserting": "正在插入", "Nothing to insert": "没有可插入的内容",
    "Insert did not run": "插入操作未执行", "Dry run: planned, nothing typed": "演练：已规划，未输入任何内容", "Inserted": "已插入",
    "Typed \"%@\"": "已输入“%@”", "Clicked": "已点击", "Double-clicked": "已双击",
    "Pressed %@": "已按下 %@", "Scrolled": "已滚动", "Dragged": "已拖动", "Moved": "已移动",
    "Waited %d ms": "等待了 %d 毫秒", "Said \"%@\"": "说：“%@”",
    "Looked closer": "仔细查看", "Pressed": "已按下", "Focused": "已聚焦",
    "Opened %@": "已打开 %@", "Pointed": "已指向", "Pointed at \"%@\"": "指向“%@”",
    "Cleared the drawings": "已清除绘图",
    "Highlighted": "已高亮", "Circled": "已圈出", "Drew a line": "画了一条线", "Drew an arrow": "画了一个箭头",
    "Drew": "已绘制", "Marked": "已标记", "Showed step %d": "显示步骤 %d", "Labelled": "已标注",
    "Showed a note": "显示了备注", "Erased a drawing": "已擦除绘图", "Answered": "已回答",
    "%@ \"%@\"": "%@“%@”",

    # Overlay / client UI
    "Idle": "空闲", "Listening": "正在聆听", "Thinking": "正在思考", "Working": "正在操作",
    "Paused": "已暂停", "Waiting for you": "等待你的确认", "Error": "错误", "Done": "完成",
    "Freefall is %@": "Freefall 正在%@", "Freefall, %@": "Freefall，%@", "Freefall%@": "Freefall%@",
    "Freefall%1$@. %2$@": "Freefall%1$@。%2$@",
    "%1$@. Hold %2$@ to talk.": "%1$@。按住 %2$@ 说话。",
    "Freefall: hold %@ to talk. Not sending anything.": "Freefall：按住 %@ 说话。当前不发送任何内容。",
    "Freefall command box": "Freefall 命令框",
    "Freefall wants to %@ in %d seconds": "Freefall 想在 %d 秒内%@",
    "Freefall note: %@": "Freefall 备注：%@", "Freefall's answer": "Freefall 的回答",
    "Copy the answer": "复制回答", "Dismiss the answer (Esc)": "关闭回答（Esc）", "Do it now": "立即执行",
    "Blocked by %@": "被 %@ 阻挡", "Blocked by another window": "被另一个窗口阻挡",
    "Blocked by another app": "被其他应用阻挡", "Blocked for safety": "因安全原因被拦截",
    "Check Screen Recording permission": "请检查“屏幕录制”权限",
    "Choose an app to share": "请选择要共享的应用", "Show the shared app's window": "请显示共享应用的窗口",
    "Screen capture failed. Try reconnecting.": "屏幕捕获失败，请尝试重新连接。",
    "Approve Freefall in System Settings > General > Login Items.": "请在“系统设置 > 通用 > 登录项”中批准 Freefall。",
    "Available once Freefall runs as an app from its bundle.": "当 Freefall 以应用包形式运行时可用。",
    "Could not turn on launch at login.": "无法开启登录时启动。",
    "Could not turn off launch at login.": "无法关闭登录时启动。",
    "Could not start the brain (%@): %@": "无法启动大脑（%@）：%@",
    "Drawing": "绘图", "Erase this drawing": "擦除此绘图",
    "Erase drawings in this window": "擦除此窗口中的绘图", "Erase all drawings": "擦除所有绘图",
    "Download progress": "下载进度", "%d percent": "%d%%", "%d%%": "%d%%",
    "Download": "下载", "Restart": "重启", "Later": "稍后", "OK": "确定",

    # AppKit menus / titles
    "Edit": "编辑", "Undo": "撤销", "Redo": "重做", "Cut": "剪切", "Paste": "粘贴",
    "Select All": "全选", "Quit Freefall": "退出 Freefall", "Settings…": "设置…",
    "Settings": "设置", "History": "历史", "What Freefall sends": "Freefall 发送的内容",

    # Main app / settings / history / popover strings present as literals
    "Behaviour": "行为", "Input mode": "输入模式", "Drawing on screen": "在屏幕上绘图",
    "Let Freefall draw on my screen": "允许 Freefall 在我的屏幕上绘图",
    "Boxes, arrows, numbered steps, notes and written answers. Esc clears them; click one to dismiss it.": "方框、箭头、编号步骤、备注和文字回答。按 Esc 可清除；点击可关闭。",
    "Let the model see its drawings": "允许模型看到它自己的绘图",
    "On: the drawings are in the screenshots, so the model can check where it drew. Private mode never includes them.": "开启：截图中会包含绘图，模型可以检查绘图位置。隐私模式绝不包含绘图。",
    "Pointer speed": "指针速度", "Slow": "慢", "Normal": "正常", "Fast": "快",
    "Show the buddy": "显示屏幕助手", "Follow my cursor when idle": "空闲时跟随鼠标指针",
    "Careful": "谨慎", "Careful waits for the screen to settle after every step.": "“谨慎”会在每一步之后等待屏幕稳定。",
    "Speed": "速度", "Setup": "初始设置", "Onboarding": "初始设置向导",
    "Run onboarding again": "重新运行初始设置",
    "Opens the first-run setup from the start. Your settings and consent stay.": "从头打开首次设置向导。你的设置和已同意的授权保持不变。",
    "Ask before sending, deleting, paying or entering a password": "发送、删除、付款或输入密码前先询问",
    "Everything else runs without asking. Off: Freefall never asks.": "其他操作无需询问直接执行。关闭后：Freefall 绝不询问。",
    "Countdown": "倒计时",
    "How long a confirmation waits. If you don't choose Now, Freefall does not do it.": "确认等待的时长。如果你不点“立即”，Freefall 就不会执行。",
    "Allow Drive mode": "允许驾驶模式",
    "Drive uses your real mouse and keyboard. Press Esc twice to stop.": "驾驶模式会使用你真实的鼠标和键盘。按两次 Esc 可停止。",
    "Stop": "停止", "Esc twice, always on": "按两次 Esc，始终启用",
    "Pointer tolerance": "指针容差", "Used in Drive and Dry-run.": "用于驾驶模式和演练。",
    "Brain": "大脑", "Connected": "已连接", "Start the brain automatically": "自动启动大脑",
    "When nothing answers at a local brain URL, Freefall starts one with your model and keys.": "当本地大脑 URL 没有响应时，Freefall 会使用你的模型和密钥启动一个。",
    "Provider and model": "提供商和模型", "API keys": "API 密钥", "Key": "密钥",
    "Saved in Keychain": "已保存在钥匙串", "Paste the key": "粘贴密钥", "Save": "保存",
    "Keys stay in your login Keychain. Freefall hands the selected model's key (and the OpenAI key, for voice) only to the brain it starts on this Mac, as that process's environment: never over the network, never to files or logs. Saving a key or changing the model restarts that brain. A brain you start yourself, or a remote one, uses its own environment.": "密钥保存在你的登录钥匙串中。Freefall 只会把所选模型的密钥（以及用于语音的 OpenAI 密钥）作为启动大脑进程的环境变量交给它：绝不通过网络发送，绝不写入文件或日志。保存密钥或更改模型会重启该大脑。你自己启动的或远程的大脑使用它自己的环境。",
    "What leaves your Mac": "离开这台 Mac 的内容",
    "Every window on the display you are using streams to the model while Freefall runs, plus your voice and the text of the app you are using.": "Freefall 运行期间，你当前显示器上的所有窗口都会传给模型，同时还包括你的语音以及你正在使用的应用的文字。",
    "Only that app's windows are sent; everything else is blacked out, and Freefall reads and acts in that app only.": "只发送该应用的窗口；其他内容会被涂黑，且 Freefall 只在该应用内读取和操作。",
    "What the model sees": "模型能看到什么", "Let the model see Freefall": "允许模型看到 Freefall",
    "Off: the buddy, pills and popover are hidden from screen capture.": "关闭：屏幕助手、状态胶囊和弹出框会被隐藏，不会出现在屏幕捕获中。",
    "Permissions": "权限", "Microphone": "麦克风", "Open": "打开", "Allow": "允许", "Open Settings": "打开设置",
    "Push to talk (hold)": "按住说话", "Open the command box": "打开命令框", "Stop everything": "停止一切",
    "Also stop with": "也可以这样停止", "Confirm / cancel": "确认 / 取消",
    "Esc twice always stops everything and cannot be changed. Shortcuts macOS already uses (Spotlight, screenshots, app switching and others) are refused.": "连按两次 Esc 始终会停止一切，且无法更改。macOS 已占用的快捷键（聚焦搜索、截屏、切换应用等）会被拒绝。",
    "Restore ⌃Space": "恢复 ⌃Space", "Plugins": "插件",
    "System default": "系统默认", "Format": "格式", "24 kHz mono, 40 ms chunks": "24 kHz 单声道，40 ms 分块",
    "The microphone opens while you hold the talk keys, and stays open while Live is on. A chosen microphone that is unplugged falls back to the system default.": "按住说话快捷键时会打开麦克风；实时模式开启期间麦克风会保持打开。若所选麦克风被拔出，会回退到系统默认设备。",
    "Voice stays on this Mac": "语音留在这台 Mac 上",
    "Your speech is turned into text by a Whisper server on this Mac (%@), never sent to a cloud service. The text of your request still goes to the model you picked. Live mode stays off while this is on, because it streams your voice to its model. Set up the server once: the README section Voice that stays on your Mac.": "你的语音由这台 Mac 上的 Whisper 服务器转成文字（%@），绝不会发送到云端服务。你的请求文字仍会发送给你选择的模型。开启此项时实时模式会保持关闭，因为它会把语音流式发送给模型。请先配置一次服务器：README 中的“语音留在这台 Mac 上”一节。",
    "Language": "语言",
    "The language you speak. It goes to speech to text and tells the model how to read your request. Applies to the brain Freefall starts.": "你说的语言。它会传给语音转文字服务，并告诉模型如何理解你的请求。仅对 Freefall 启动的大脑生效。",
    "Spoken replies": "语音回答", "Speak replies": "朗读回答",
    "Voice engine": "语音引擎", "On this Mac": "本机", "OpenAI (cloud)": "OpenAI（云端）",
    "Voice": "声音", "Default": "默认", "Rate": "语速", "Speech rate": "语速",
    "Test": "测试",
    "Spoken on this Mac: no key, nothing leaves your computer. The talk keys or Esc stop it at once.": "在本机朗读：无需密钥，任何内容都不会离开你的电脑。按说话快捷键或 Esc 可立即停止。",
    "Each reply's text goes to OpenAI with your OpenAI key and plays as it streams. The talk keys or Esc stop it at once.": "每条回答的文本都会用你的 OpenAI 密钥发送给 OpenAI，并在流式返回时播放。按说话快捷键或 Esc 可立即停止。",
    "Needs an OpenAI key (Settings > Models). Until then replies are spoken on this Mac.": "需要 OpenAI 密钥（设置 > 模型）。在此之前会在本机朗读回答。",
    "Startup": "启动", "Open Freefall at login": "登录时打开 Freefall",
    "Check for updates once a day": "每天检查一次更新",
    "Asks GitHub for a newer signed release and only tells you; nothing downloads without your OK. Off: Freefall checks only when you pick Check for Updates in the menu-bar icon's right-click menu.": "向 GitHub 查询是否有更新的已签名版本，并且只通知你；未经你确认不会下载任何内容。关闭后：只有你在菜单栏图标的右键菜单中选择“检查更新”时才会检查。",
    "Memory": "记忆", "Remember my recent tasks and preferences": "记住我最近的任务和偏好",
    "Kept only on this Mac in ~/.freefall/memory.json (readable by you alone). A short summary goes to the model you picked with each request, so it plans with your context. Nothing else leaves the Mac.": "只保存在这台 Mac 的 ~/.freefall/memory.json 中（只有你能读取）。每次请求都会把简短摘要发送给你选择的模型，便于它结合你的上下文规划。其他内容不会离开这台 Mac。",
    "Nothing remembered yet.": "还没有记住任何内容。", "Preference": "偏好", "Task": "任务", "Clear memory": "清除记忆",
    "Notes for one app": "单个应用的备注",
    "Instructions the model follows in one app only, such as how to sign emails in your mail app. An app's notes are sent only with requests while that app is the one Freefall works in or the one in front, never for other apps. They never turn confirmations off.": "模型只会在某个应用中遵循的指令，例如如何在邮件应用中签名。只有当 Freefall 在该应用中工作或该应用在最前面时，该应用的备注才会随请求发送，绝不会发送给其他应用。备注绝不会关闭确认提示。",
    "Notes are off in the brain's config (app_notes = false), so none are sent.": "大脑配置中已关闭备注功能（app_notes = false），因此不会发送任何备注。",
    "Remove": "移除", "App": "应用", "Choose a running app": "选择正在运行的应用",
    "Note": "备注", "One line, up to 200 characters": "一行，最多 200 个字符", "Add note": "添加备注",
    "Remove all notes for %@?": "删除“%@”的全部备注？", "this app": "此应用",
    "Remove all notes": "删除全部备注",
    "Every note for this app is deleted. This cannot be undone.": "此应用的全部备注都会被删除，且无法撤销。",
    "Version %@. Open source, model-agnostic.": "版本 %@。开源，不绑定模型。",
    "Connected": "已连接", "Not reachable": "无法连接", "Not connected": "未连接",
    "Search tasks": "搜索任务", "Today": "今天", "Yesterday": "昨天", "Earlier": "更早",
    "No tasks yet": "还没有任务", "No tasks match your search": "没有匹配的任务",
    "Replay in Dry-run": "在演练中重放", "Copy log": "复制日志",
    "See": "看", "Send": "发送", "Think": "思考", "Act": "操作", "App": "应用", "Check": "检查",
    "Waited for you": "等待你的时间", "waited %.1f s for you": "为你等待了 %.1f 秒",
    "%.2f s": "%.2f 秒", "%@, %.1f seconds": "%@，%.1f 秒",
    "Action %d, %@, %.1f seconds: think %d milliseconds, act %d": "操作 %d，%@，共 %.1f 秒：思考 %d 毫秒，执行 %d 毫秒",
    "%@ %@ · %@ · %d actions · %.1f s": "%@ %@ · %@ · %d 个操作 · %.1f 秒",
    ", %.1f s of it waiting for you": "，其中 %.1f 秒在等待你",
    "%.0f s": "%.0f 秒", "%.0f min": "%.0f 分钟", "%.0f h": "%.0f 小时", "%d s": "%d 秒",
    "Dry-Run": "演练", "Background": "后台", "Drive": "驾驶", "Guide": "引导",
    "Shows what it would do. Nothing is clicked.": "展示它将要做什么，不会点击任何东西。",
    "Acts in your apps while you keep working. Your pointer stays put.": "在你的应用中替你操作，同时你可以继续工作。鼠标指针保持不动。",
    "Uses your real mouse and keyboard. Move to take over.": "使用你真实的鼠标和键盘。移动鼠标即可接管。",
    "Explains, points and draws. You do the clicking; it never acts.": "解释、指向并绘图。由你来点击，它绝不操作。",
    "Turn on Allow Drive mode in Settings first": "请先在设置中开启“允许驾驶模式”",
    "Before Freefall starts": "在 Freefall 启动之前",
    "Share the whole screen": "共享整个屏幕", "Use Private mode instead": "改用隐私模式",
    "Directory": "通讯录", "Search": "搜索", "Search people": "搜索联系人", "No search yet": "尚未搜索",
    "Only %@": "仅 %@", "Your screen": "你的屏幕", "This Mac only": "仅本机",
    "Act": "操作", "See": "看", "Hear": "听", "Practice: Directory": "练习：通讯录",
    "Results for Jev: Jev Lindqvist": "Jev 的搜索结果：Jev Lindqvist",
    "“Search the directory for Jev”": "“在通讯录里搜索 Jev”",
    "Clicking the search field": "正在点击搜索框", "Typing Jev": "正在输入 Jev", "Pressing Search": "正在按“搜索”",
    "Watch it search a practice app.": "看它在练习应用中搜索。",
    "You said: search the directory for Jev.": "你说：在通讯录里搜索 Jev。",
    "Done. Your pointer never moved.": "完成。你的指针一步都没动。",
    "Already on this Mac. Turns your speech into text here.": "已在这台 Mac 上。在本机把语音转成文字。",
    "Speech recognition": "语音识别", "Understand speech with": "语音识别方式",
    "Models on this Mac": "这台 Mac 上的模型",
    "On-device speech is not part of this brain. Freefall.dmg includes it; for a source install with Python 3.12 or 3.13, run in the Freefall folder: make app": "此大脑未包含端侧语音功能。Freefall.dmg 中已包含；源码安装且使用 Python 3.12 或 3.13 时，请在 Freefall 文件夹中运行：make app",
    "On-device speech needs Python 3.12 or 3.13. Install Python 3.13, delete the .venv folder in the Freefall folder, then run: make app": "端侧语音需要 Python 3.12 或 3.13。请安装 Python 3.13，删除 Freefall 文件夹中的 .venv 文件夹，然后运行：make app",
    "Your voice goes to a cloud service. Download a model below (from Hugging Face) to transcribe on this Mac instead, with no key.": "你的语音会发送到云端服务。可在下方下载模型（来自 Hugging Face），改在本机转写，无需密钥。",
    "Used for the talk keys. Your voice stays on this Mac; the text of what you say still goes to your model. Live mode stays off while a model here is in use, because it streams your voice to its model.": "用于说话快捷键。你的语音留在这台 Mac 上；你所说的文字仍会发送给你的模型。使用本机模型期间实时模式会保持关闭，因为它会把语音流式发送给模型。",
    "On-device speech needs Python 3.12 or 3.13 in this brain. You can still use the cloud, or set it up later in Settings > Voice.": "端侧语音需要此大脑使用 Python 3.12 或 3.13。你仍然可以使用云端，也可以稍后在“设置 > 语音”中配置。",
    "On-device speech is not part of this brain. Freefall.dmg includes it. You can still use the cloud.": "此大脑未包含端侧语音功能。Freefall.dmg 中已包含。你仍然可以使用云端。",
    "Write replies in Chinese": "用中文回答",
    "The brain did not answer. Try again in a moment.": "大脑没有响应，请稍后再试。",
    "Reading the screen…": "正在读取屏幕…", "No selection": "未选择",
    "Dry-run": "演练", "On": "开", "Off": "关", "idle": "空闲",
    "Planned %d step. Nothing was clicked.": "已规划 %d 步。未点击任何东西。",
    "Planned %d steps. Nothing was clicked.": "已规划 %d 步。未点击任何东西。",
    "Turn it on here or later in Settings > Privacy.": "可以在这里开启，或稍后在“设置 > 隐私”中开启。",
    "platform.openai.com/api-keys": "platform.openai.com/api-keys",
    "console.anthropic.com/settings/keys": "console.anthropic.com/settings/keys",
    "aistudio.google.com/apikey": "aistudio.google.com/apikey",
    "platform.deepseek.com/api_keys": "platform.deepseek.com/api_keys",
    "to talk, in any app.": "说话，适用于任意应用。",
    "Safety": "安全", "Keys": "快捷键",
    "General": "通用", "Models": "模型", "Shortcuts": "快捷键", "Privacy": "隐私", "About": "关于",
    "In use": "使用中", "Selected": "已选择", "Not now": "暂不", "Not selected": "未选择",
    "%@: %@": "%@：%@", "Choose %@ for %@": "为%@选择%@",
    "Sources": "来源", "Stop everything": "停止一切",
    "Not connected (system default)": "未连接（使用系统默认）",
    "Your speech is turned into text by a Whisper server on this Mac (%@), never sent to a cloud service. The text of your request still goes to the model you picked. Live mode stays off while this is on, because it streams your voice to its model. Set up the server once: the README section Voice that stays on your Mac.": "你的语音由这台 Mac 上的 Whisper 服务器转成文字（%@），绝不会发送到云端服务。你的请求文字仍会发送给你选择的模型。开启此项时实时模式会保持关闭，因为它会把语音流式发送给模型。请先配置一次服务器：README 中的“语音留在这台 Mac 上”一节。",
    "Freefall": "Freefall",
    "%@": "%@",
    "Recommended. Accurate and quick, 25 European languages.": "推荐。准确且快速，支持 25 种欧洲语言。",
    "Fastest, but misses more words. English, French, German or Spanish. Uses your Mac's language by default.": "速度最快，但漏词较多。支持英语、法语、德语或西班牙语。默认跟随你 Mac 的系统语言。",
    "Smallest, 99 languages. About 2 s a sentence on an Intel Mac; weak on single words.": "体积最小，支持 99 种语言。在 Intel Mac 上每句约 2 秒；识别单个词较弱。",
    "Accurate, 99 languages. Slow without a recent Mac: about 10 s a sentence on Intel. Uses up to 4 GB of memory.": "准确，支持 99 种语言。在较旧的 Mac 上较慢：Intel 上每句约 10 秒，最多占用 4 GB 内存。",
})

# Info.plist permission prompts shown by macOS.
INFO_PLIST: dict[str, str] = {
    "CFBundleDisplayName": "Freefall",
    "CFBundleName": "Freefall",
    "NSHumanReadableCopyright": "MIT 许可证",
    "NSScreenCaptureUsageDescription": "Freefall 会查看你的屏幕，以便了解你询问的内容并检查自己的操作结果。",
    "NSMicrophoneUsageDescription": "Freefall 会在你按住说话快捷键时聆听，让你可以用语音下达指令。",
    "NSAppleEventsUsageDescription": "Freefall 会在你要求时使用 Apple Events 控制这台 Mac 上的应用。",
    "NSAccessibilityUsageDescription": "Freefall 使用“辅助功能”权限替你按按钮、在应用中输入文字，并在你触碰鼠标或键盘时立刻停止。",
}


def _escape(value: str) -> str:
    out = (
        value.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
        .replace("\r", "\\r")
        .replace("\t", "\\t")
    )
    return out


def _render(mapping: dict[str, str]) -> str:
    lines = [
        "/* Simplified Chinese localization generated by scripts/zh_hans.py. */",
        "/* Do not edit by hand: edit the dictionary in scripts/zh_hans.py and regenerate. */",
        "",
    ]
    for key, value in mapping.items():
        lines.append(f'"{_escape(key)}" = "{_escape(value)}";')
    lines.append("")
    return "\n".join(lines)


def generate() -> list[Path]:
    RES.mkdir(parents=True, exist_ok=True)
    loc = RES / "Localizable.strings"
    info = RES / "InfoPlist.strings"
    loc.write_text(_render(UI), encoding="utf-8")
    info.write_text(_render(INFO_PLIST), encoding="utf-8")
    return [loc, info]


# Matches the UI string literals the app shows through SwiftUI's automatic
# localization, plus AppKit titles and L("...") keys. Used only by --check.
_UI_CALL = re.compile(
    r'(?:Text|Button|Label|Toggle|Section|Picker|TextField|SecureField|FormHeader|'
    r'SectionHeader\(text:|OBSwitch\(title:|OBStatusTag\([^)]*onText:|NSMenuItem\(title:|'
    r'withTitle:|NSMenu\(title:|accessibilityLabel\(|\.help\(|\.accessibilityHint\(|'
    r'\.obControl\(|\.obLabel\(|L\()\s*\(?"((?:[^"\\]|\\.)*)"'
)


def _decode(swift_literal: str) -> str:
    # Decode the escapes used in the source strings we localize.
    out: list[str] = []
    i = 0
    while i < len(swift_literal):
        ch = swift_literal[i]
        if ch == "\\" and i + 1 < len(swift_literal):
            nxt = swift_literal[i + 1]
            if nxt == "u" and i + 2 < len(swift_literal) and swift_literal[i + 2] == "{":
                end = swift_literal.find("}", i + 3)
                if end != -1:
                    out.append(chr(int(swift_literal[i + 3 : end], 16)))
                    i = end + 1
                    continue
            mapping = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\", "'": "'"}
            if nxt in mapping:
                out.append(mapping[nxt])
                i += 2
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def untranslated_literals() -> list[tuple[str, str, int]]:
    missing: list[tuple[str, str, int]] = []
    for path in sorted((ROOT / "app" / "Sources").rglob("*.swift")):
        text = path.read_text(encoding="utf-8")
        for m in _UI_CALL.finditer(text):
            raw = m.group(1)
            # Interpolated strings are format keys; check them too, with \(...) -> %@.
            value = _decode(raw)
            if value in UI:
                continue
            # Skip obvious non-UI literals (identifiers, URLs, tokens).
            if len(value) < 2 or not re.search(r"[A-Za-z]", value):
                continue
            if re.match(r"^[a-z0-9_.\-]+$", value) or value.startswith(("http", "com.", "public.", "kAX", "NS", "UTType", "CFBundle", "AX")):
                continue
            line = text.count("\n", 0, m.start()) + 1
            missing.append((str(path.relative_to(ROOT)), value, line))
    return missing


def main(argv: list[str]) -> int:
    if "--check" in argv:
        missing = untranslated_literals()
        for path, value, line in missing:
            print(f"{path}:{line}: {value}")
        print(f"\n{len(missing)} UI literal(s) without a translation in scripts/zh_hans.py")
        return 1 if missing else 0
    for path in generate():
        n = len(UI) if path.name == "Localizable.strings" else len(INFO_PLIST)
        print(f"wrote {path.relative_to(ROOT)} ({n} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
