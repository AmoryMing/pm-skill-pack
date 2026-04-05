#!/usr/bin/env python3
"""
自动录制教程场景 v4：动作-旁白配对 + 配置面板展示
"""

import argparse
import json
import os
import time
from playwright.sync_api import sync_playwright

# ========================================================================
# 场景配置：每个 act = {action + narrate + post_wait}
#
# 原则：narrate 只能描述画面上正在发生或刚发生的事
# ========================================================================

SCENARIOS = {
    "S0-3": {
        "title": "Hello World：第一次对话",

        "intro": {
            "narrate": "本节演示第一次使用画图智能体。我们先查看它的配置信息，再用一句简单的问候，测试智能体能否准确介绍自己的能力。",
            "hold": 9.0,
        },

        "acts": [
            # ---- 第一部分：查看配置 ----
            {
                "action": "open_settings",
                "narrate": "点击右上角的设置按钮，打开配置中心。",
                "post_wait": 3.0,
            },
            {
                "action": "wait",
                "seconds": 2.0,
                "narrate": "可以看到当前应用是画图智能体，使用通义千问模型，温度设置为零点零一。",
                "post_wait": 5.0,
            },
            {
                "action": "scroll_config_down",
                "narrate": "往下滚动，查看工具和 MCP 配置。",
                "post_wait": 5.0,
            },
            {
                "action": "close_settings",
                "narrate": "配置确认完毕，关闭设置面板。",
                "post_wait": 2.0,
            },

            # ---- 第二部分：发起对话 ----
            {
                "action": "new_chat",
                "narrate": "点击新对话，从一个干净的会话开始。",
                "post_wait": 2.0,
            },
            {
                "action": "type_prompt",
                "text": "你好，介绍一下你能帮我做什么",
                "narrate": "在对话框输入：你好，介绍一下你能帮我做什么。",
                "post_wait": 5.0,
            },
            {
                "action": "send",
                "narrate": "按回车发送。",
                "post_wait": 0.5,
            },
            {
                "action": "wait_response",
                "timeout": 90,
                "narrate": "智能体正在思考和组织回复。",
                "post_wait": 0,
            },
            {
                "action": "wait",
                "seconds": 5.0,
                "narrate": None,
            },
        ],

        "outro": {
            "narrate": "可以看到，智能体清楚地列出了自己的核心能力，包括企业数据查询、专业图表绘制和文档生成。回复结构清晰、内容具体，和刚才在配置中心看到的工具技能是对应的。基础配置正常，可以进入后续的功能测试。",
            "hold": 14.0,
        },
    }
}

SITE_URL = "http://<YOUR_DISCOURSE_HOST>:6130/skill-agent"
USERNAME = "<YOUR_USERNAME>"
PASSWORD = "<YOUR_USERNAME>"


# ===================== 页面操作函数 =====================

def login(page):
    page.goto(SITE_URL, wait_until="networkidle", timeout=30000)
    page.wait_for_timeout(3000)
    if page.query_selector('#form_item_username'):
        page.fill('#form_item_username', USERNAME)
        page.fill('input[type="password"]', PASSWORD)
        page.click('button:has-text("登 录")')
        page.wait_for_timeout(5000)
        print("  [login] done")
    else:
        print("  [login] already in")
    page.wait_for_selector('textarea', timeout=15000)
    page.wait_for_timeout(2000)
    print("  [login] UI ready")


def do_new_chat(page):
    btn = page.query_selector('button[aria-label="开始新对话"]')
    if btn:
        btn.click()
        page.wait_for_timeout(2000)
    print("  [act] new_chat")


def do_type_prompt(page, text):
    ta = page.query_selector('textarea.main-input') or page.query_selector('textarea')
    if ta:
        ta.click()
        page.wait_for_timeout(200)
        ta.fill(text)
        page.wait_for_timeout(300)
    print(f"  [act] type: {text[:40]}...")


def do_send(page):
    ta = page.query_selector('textarea.main-input') or page.query_selector('textarea')
    if ta:
        ta.press("Enter")
        page.wait_for_timeout(500)
    print("  [act] send")


def do_wait_response(page, timeout_s=90):
    print("  [act] waiting response...", end="", flush=True)
    start = time.time()
    page.wait_for_timeout(3000)
    while time.time() - start < timeout_s:
        ph = page.evaluate("() => document.querySelector('textarea')?.placeholder || ''")
        if "继续对话" in ph:
            break
        if time.time() - start > 8:
            has_stop = page.evaluate("() => !!document.querySelector('[class*=\"stop\"]')")
            if not has_stop:
                page.wait_for_timeout(2000)
                break
        page.wait_for_timeout(1000)
    print(f" {time.time()-start:.1f}s")


def do_open_settings(page):
    setting_icon = page.query_selector('.anticon-setting')
    if setting_icon:
        btn = setting_icon.evaluate_handle('el => el.closest("button")')
        if btn:
            btn.as_element().click()
            page.wait_for_timeout(2000)
    print("  [act] open_settings")


def do_scroll_config_down(page):
    page.evaluate("""() => {
        const el = document.querySelector('.config-scroll');
        if (el) el.scrollTop = el.scrollHeight;
    }""")
    page.wait_for_timeout(500)
    print("  [act] scroll_config_down")


def do_close_settings(page):
    close = page.query_selector('.close-btn')
    if close:
        close.click()
        page.wait_for_timeout(1000)
    print("  [act] close_settings")


def do_scroll_top(page):
    page.evaluate("""() => {
        const el = document.querySelector('[class*="message-list"], [class*="chat-body"], main');
        if (el) el.scrollTop = 0;
    }""")
    page.wait_for_timeout(500)
    print("  [act] scroll_top")


def do_scroll_bottom(page):
    page.evaluate("""() => {
        const el = document.querySelector('[class*="message-list"], [class*="chat-body"], main');
        if (el) el.scrollTop = el.scrollHeight;
    }""")
    page.wait_for_timeout(500)
    print("  [act] scroll_bottom")


ACTION_MAP = {
    "new_chat": do_new_chat,
    "type_prompt": lambda page, act: do_type_prompt(page, act["text"]),
    "send": do_send,
    "wait_response": lambda page, act: do_wait_response(page, act.get("timeout", 90)),
    "scroll_to_top": do_scroll_top,
    "scroll_to_bottom": do_scroll_bottom,
    "open_settings": do_open_settings,
    "scroll_config_down": do_scroll_config_down,
    "close_settings": do_close_settings,
    "wait": lambda page, act: page.wait_for_timeout(int(act.get("seconds", 1) * 1000)),
}


# ===================== 旁白构建 =====================

def fmt_ts(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h:02d}:{m:02d}:{sec:06.3f}"


def build_narration(events):
    """
    从事件列表构建旁白脚本。
    规则：每段旁白之间至少间隔 1s，配音时长按 4字/秒 估算。
    """
    segments = []
    cursor = 0.0
    seg_id = 1

    for evt in events:
        if not evt.get("text"):
            continue

        t = evt["time"]
        text = evt["text"]
        phase = evt.get("phase", "body")

        est_dur = max(3.0, len(text) / 4.0)
        start = max(t, cursor + 1.0)
        end = start + est_dur

        segments.append({
            "id": seg_id,
            "text": text,
            "start": fmt_ts(start),
            "end": fmt_ts(end),
            "phase": phase,
        })
        seg_id += 1
        cursor = end

    return segments


def generate_srt(segments, path):
    lines = []
    for s in segments:
        lines.append(str(s["id"]))
        lines.append(f"{s['start'].replace('.', ',')} --> {s['end'].replace('.', ',')}")
        lines.append(s["text"])
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ===================== 主录制流程 =====================

def execute_scenario(scenario_id, output_dir):
    sc = SCENARIOS[scenario_id]
    print(f"\n{'='*60}")
    print(f"  {scenario_id}: {sc['title']}")
    print(f"{'='*60}\n")

    os.makedirs(output_dir, exist_ok=True)
    vdir = os.path.join(output_dir, "raw_videos")
    os.makedirs(vdir, exist_ok=True)

    narration_events = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            record_video_dir=vdir,
            record_video_size={"width": 1920, "height": 1080},
        )
        page = ctx.new_page()
        vid_t0 = time.time()

        # ---- 登录 ----
        login(page)
        login_offset = time.time() - vid_t0

        # ---- 开场白 ----
        intro = sc["intro"]
        intro_hold = intro["hold"]
        narration_events.append({"time": 0.0, "text": intro["narrate"], "phase": "intro"})
        print(f"  [intro] hold {intro_hold}s")
        page.wait_for_timeout(int(intro_hold * 1000))
        page.wait_for_timeout(1000)

        # ---- 操作序列 ----
        op_t0 = time.time()
        for act in sc["acts"]:
            action = act["action"]
            t_rel = (time.time() - op_t0) + intro_hold + 1.0

            if act.get("narrate"):
                narration_events.append({
                    "time": t_rel,
                    "text": act["narrate"],
                    "phase": "body",
                })

            handler = ACTION_MAP.get(action)
            if handler:
                if action in ("type_prompt", "wait_response", "wait"):
                    handler(page, act)
                else:
                    handler(page)

            pw = act.get("post_wait", 0)
            if pw > 0:
                page.wait_for_timeout(int(pw * 1000))

        op_end = (time.time() - op_t0) + intro_hold + 1.0

        # ---- 结尾评述 ----
        outro = sc["outro"]
        outro_hold = outro["hold"]
        narration_events.append({"time": op_end + 1.0, "text": outro["narrate"], "phase": "outro"})
        page.screenshot(path=os.path.join(output_dir, "final_frame.png"))
        print(f"  [outro] hold {outro_hold}s")
        page.wait_for_timeout(int(outro_hold * 1000))
        page.wait_for_timeout(1000)

        total_t = time.time() - vid_t0
        video_path = page.video.path()
        ctx.close()
        browser.close()

    # ---- 构建旁白 & 字幕 ----
    segments = build_narration(narration_events)

    script_path = os.path.join(output_dir, "script.json")
    with open(script_path, "w", encoding="utf-8") as f:
        json.dump(segments, f, indent=2, ensure_ascii=False)

    srt_path = os.path.join(output_dir, "subtitles.srt")
    generate_srt(segments, srt_path)

    meta = {
        "login_offset": login_offset,
        "total_video_time": total_t,
        "narration_events": narration_events,
    }
    with open(os.path.join(output_dir, "events.json"), "w") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False, default=str)

    print(f"\n  旁白时间轴:")
    for s in segments:
        print(f"    #{s['id']} [{s['phase']:5s}] {s['start']} -> {s['end']}  {s['text'][:40]}")
    print(f"\n  Video: {video_path}")
    print(f"  Login: {login_offset:.1f}s (will trim)")
    print(f"  Total: {total_t:.1f}s")

    return {
        "video_path": video_path,
        "script_path": script_path,
        "srt_path": srt_path,
        "output_dir": output_dir,
        "login_offset": login_offset,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", default="S0-3", choices=list(SCENARIOS.keys()))
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    if not args.output:
        base = os.path.dirname(os.path.abspath(__file__))
        args.output = os.path.join(base, f"output_{args.scenario}")

    result = execute_scenario(args.scenario, args.output)
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
