#!/usr/bin/env python3
"""
SudoShayanNA (roseshayan) — Bespoke GitHub Profile SVG Generator.

Generates dark (Obsidian Ultraviolet) and light (Frost Violet Studio) SVG assets
using live public GitHub data. Pure Python stdlib — zero third-party dependencies.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import math
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = "roseshayan"
DISPLAY_HANDLE = "SudoShayanNA"
FULL_NAME = "Shayan Namayandeh"
WEBSITE = "devshayan.ir"
LOCATION = "Tehran, IR"

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "bg_top": "#070610",
        "bg_mid": "#0C091B",
        "bg_bot": "#05040B",
        "card": "#0F0C20",
        "card_alt": "#14102A",
        "card_border": "#2A2250",
        "card_border_hi": "#7C3AED",
        "accent": "#A855F7",
        "accent_deep": "#7C3AED",
        "accent_soft": "#C084FC",
        "cyan": "#22D3EE",
        "emerald": "#10B981",
        "amber": "#F59E0B",
        "rose": "#F43F5E",
        "indigo": "#6366F1",
        "text": "#F8FAFC",
        "text_sub": "#CBD5E1",
        "text_muted": "#94A3B8",
        "text_dim": "#64748B",
        "grid_line": "#1D1836",
        "empty_cell": "#151228",
        "heat": ["#151228", "#3B1578", "#6D28D9", "#A855F7", "#22D3EE"],
        "chrome_hi": "#FFFFFF",
        "chrome_mid": "#CBD5E1",
        "chrome_lo": "#64748B",
        "pill_bg": "#1A1433",
        "pill_border": "#3B2F6B",
        "terminal_bar": "#16122B",
        "term_border": "#2E2656",
        "glow_opacity": "0.38",
        "glow_soft": "0.18",
        "trace_opacity": "0.42",
        "shimmer_a": "rgba(168,85,247,0)",
        "shimmer_b": "rgba(192,132,252,0.18)",
        "shadow_color": "#000000",
        "shadow_opacity": "0.45",
        "dot_red": "#FF5F57",
        "dot_yel": "#FEBC2E",
        "dot_grn": "#28C840",
        "divider": "#231C42",
        "spark_fill_op": "0.28",
    },
    "light": {
        "bg_top": "#F8F7FD",
        "bg_mid": "#F1EDFB",
        "bg_bot": "#ECE6FA",
        "card": "#FFFFFF",
        "card_alt": "#F7F5FD",
        "card_border": "#DDD6FE",
        "card_border_hi": "#7C3AED",
        "accent": "#7C3AED",
        "accent_deep": "#5B21B6",
        "accent_soft": "#8B5CF6",
        "cyan": "#0891B2",
        "emerald": "#059669",
        "amber": "#D97706",
        "rose": "#E11D48",
        "indigo": "#4F46E5",
        "text": "#0F172A",
        "text_sub": "#334155",
        "text_muted": "#475569",
        "text_dim": "#64748B",
        "grid_line": "#E9E3FA",
        "empty_cell": "#ECE8F6",
        "heat": ["#ECE8F6", "#DDD6FE", "#A78BFA", "#7C3AED", "#0891B2"],
        "chrome_hi": "#1E1B4B",
        "chrome_mid": "#334155",
        "chrome_lo": "#64748B",
        "pill_bg": "#F3EEFF",
        "pill_border": "#C4B5FD",
        "terminal_bar": "#F3EEFF",
        "term_border": "#DDD6FE",
        "glow_opacity": "0.18",
        "glow_soft": "0.09",
        "trace_opacity": "0.28",
        "shimmer_a": "rgba(124,58,237,0)",
        "shimmer_b": "rgba(124,58,237,0.10)",
        "shadow_color": "#4C1D95",
        "shadow_opacity": "0.08",
        "dot_red": "#FF5F57",
        "dot_yel": "#FEBC2E",
        "dot_grn": "#28C840",
        "divider": "#E4DDF7",
        "spark_fill_op": "0.22",
    },
}

LANG_COLORS: dict[str, str] = {
    "Python": "#3B82F6",
    "PHP": "#8B5CF6",
    "MQL5": "#22D3EE",
    "MQL4": "#06B6D4",
    "Dart": "#0EA5E9",
    "Kotlin": "#A855F7",
    "HTML": "#F97316",
    "CSS": "#EC4899",
    "JavaScript": "#FACC15",
    "TypeScript": "#60A5FA",
    "Shell": "#10B981",
    "Blade": "#F43F5E",
}

FEATURED_PROJECTS: list[dict[str, Any]] = [
    {
        "slug": "speedybot",
        "repo": "SpeedyBot",
        "category": "TELEGRAM COMMERCE",
        "accent_key": "cyan",
        "pitch_1": "Automated storefront & admin console for 3x-ui",
        "pitch_2": "panels with subscriptions, trials & QR delivery.",
        "tags": ["Python", "3x-ui", "Telegram", "systemd"],
        "icon": "bolt",
    },
    {
        "slug": "nudgemate",
        "repo": "NudgeMate",
        "category": "AI VOICE AGENT",
        "accent_key": "accent",
        "pitch_1": "Voice-powered second brain & nagging reminder bot",
        "pitch_2": "built on Faster-Whisper, aiogram & LLM reasoning.",
        "tags": ["Python", "Whisper", "aiogram", "LLM"],
        "icon": "wave",
    },
    {
        "slug": "aurachart",
        "repo": "AuraChart-Studio",
        "category": "TRADING HUD",
        "accent_key": "indigo",
        "pitch_1": "Next-gen visual ergonomics for MetaTrader 4 & 5:",
        "pitch_2": "16 palettes, auto-styled objects & 60FPS HUD.",
        "tags": ["MQL5", "MQL4", "MT5", "HUD"],
        "icon": "candles",
    },
    {
        "slug": "arkorisk",
        "repo": "ArkoRisk",
        "category": "RISK ENGINE",
        "accent_key": "emerald",
        "pitch_1": "Open-source position sizing, smart break-even &",
        "pitch_2": "prop-firm risk manager for MetaTrader 5.",
        "tags": ["MQL5", "Risk Mgmt", "Prop-Firm", "MT5"],
        "icon": "shield",
    },
    {
        "slug": "formguard",
        "repo": "form-guard",
        "category": "PHP PACKAGE",
        "accent_key": "accent_soft",
        "pitch_1": "Framework-agnostic PHP validator on Packagist with",
        "pitch_2": "nested fields, files & Iranian ID/SHEBA rules.",
        "tags": ["PHP", "Composer", "Packagist", "CI"],
        "icon": "braces",
    },
    {
        "slug": "phonescope",
        "repo": "PhoneScope",
        "category": "ANDROID DIAGNOSTICS",
        "accent_key": "amber",
        "pitch_1": "Hardware monitor, speaker cleaner, sensor suite,",
        "pitch_2": "benchmarking & device reports for Android.",
        "tags": ["Flutter", "Dart", "Kotlin", "Android"],
        "icon": "phone",
    },
]


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def build_graphql_query(now_year: int) -> str:
    prev_year = now_year - 1
    return (
        f'query {{ user(login: "{USERNAME}") {{ '
        "login name bio company location websiteUrl createdAt "
        "followers { totalCount } following { totalCount } "
        "repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false, "
        "orderBy: {field: STARGAZERS, direction: DESC}) { "
        "totalCount nodes { name description url homepageUrl stargazerCount forkCount pushedAt "
        "primaryLanguage { name color } "
        "languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { "
        "edges { size node { name color } } } "
        "latestRelease { tagName publishedAt } "
        "licenseInfo { spdxId } "
        "repositoryTopics(first: 20) { nodes { topic { name } } } } } "
        "contributionsCollection { "
        "totalCommitContributions totalPullRequestContributions "
        "totalIssueContributions totalRepositoryContributions "
        "contributionCalendar { totalContributions "
        "weeks { contributionDays { date contributionCount weekday } } } } "
        f'currYear: contributionsCollection(from: "{now_year}-01-01T00:00:00Z", '
        f'to: "{now_year}-12-31T23:59:59Z") {{ contributionCalendar {{ totalContributions }} }} '
        f'prevYear: contributionsCollection(from: "{prev_year}-01-01T00:00:00Z", '
        f'to: "{prev_year}-12-31T23:59:59Z") {{ contributionCalendar {{ totalContributions }} }} '
        "} }"
    )


def fetch_github_data(token: str) -> dict[str, Any]:
    now_year = dt.datetime.now(dt.timezone.utc).year
    payload = json.dumps({"query": build_graphql_query(now_year)}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "roseshayan-profile-generator/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {e.code}: {body}") from e
    if "errors" in data and not data.get("data", {}).get("user"):
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
    return data


def normalize_stats(raw: dict[str, Any]) -> dict[str, Any]:
    u = raw["data"]["user"]
    repos = u["repositories"]["nodes"]
    repo_map = {r["name"]: r for r in repos}

    total_stars = sum(int(r.get("stargazerCount") or 0) for r in repos)
    public_repos = int(u["repositories"]["totalCount"])
    releases = sum(1 for r in repos if r.get("latestRelease") and r["latestRelease"].get("tagName"))
    live_sites = sum(1 for r in repos if r.get("homepageUrl"))

    created_year = int(str(u.get("createdAt", "2017"))[:4])
    now_utc = dt.datetime.now(dt.timezone.utc)
    years_active = max(1, now_utc.year - created_year)

    # Aggregate public language DNA
    lang_bytes: dict[str, int] = {}
    for r in repos:
        for edge in (r.get("languages") or {}).get("edges", []):
            name = edge["node"]["name"]
            if name in ("Batchfile", "PowerShell", "Dockerfile"):
                continue
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])
    total_bytes = sum(lang_bytes.values()) or 1
    lang_items = [
        {
            "name": k,
            "bytes": v,
            "pct": (v / total_bytes) * 100.0,
            "color": LANG_COLORS.get(k, "#A855F7"),
        }
        for k, v in sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    ]

    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])

    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    peak_day = max(days, key=lambda d: d["contributionCount"]) if days else {"date": "", "contributionCount": 0}

    best_streak = 0
    cur_run = 0
    for d in days:
        if d["contributionCount"] > 0:
            cur_run += 1
            if cur_run > best_streak:
                best_streak = cur_run
        else:
            cur_run = 0

    curr_year_total = (u.get("currYear") or u.get("c2026") or {}).get("contributionCalendar", {}).get("totalContributions")
    if curr_year_total is None:
        curr_year_total = int(cal["totalContributions"])
    prev_year_total = (u.get("prevYear") or u.get("c2025") or {}).get("contributionCalendar", {}).get("totalContributions")

    # Weekly totals for sparkline (last 52 weeks)
    weekly_totals = [sum(int(d["contributionCount"]) for d in w["contributionDays"]) for w in weeks][-52:]

    return {
        "login": u["login"],
        "created_year": created_year,
        "years_active": years_active,
        "public_repos": public_repos,
        "total_stars": total_stars,
        "releases": releases,
        "live_sites": live_sites,
        "repo_map": repo_map,
        "languages": lang_items[:8],
        "rolling_total": int(cal["totalContributions"]),
        "commits": int(cc["totalCommitContributions"]),
        "prs": int(cc["totalPullRequestContributions"]),
        "issues": int(cc["totalIssueContributions"]),
        "repos_created": int(cc["totalRepositoryContributions"]),
        "curr_year": now_utc.year,
        "curr_year_total": int(curr_year_total),
        "prev_year_total": int(prev_year_total) if prev_year_total is not None else None,
        "weeks": weeks,
        "weekly_totals": weekly_totals,
        "active_days": active_days,
        "peak_count": int(peak_day["contributionCount"]),
        "peak_date": peak_day["date"],
        "best_streak": best_streak,
        "updated_utc": now_utc.strftime("%Y-%m-%d %H:%M UTC"),
        "updated_short": now_utc.strftime("%b %d, %Y"),
    }


def fmt_short_date(iso_date: str) -> str:
    if not iso_date or len(iso_date) < 10:
        return ""
    try:
        d = dt.date.fromisoformat(iso_date[:10])
        return d.strftime("%b %d")
    except ValueError:
        return iso_date


def hex_s_emblem(cx: float, cy: float, scale: float, t: dict[str, Any], uid: str, theme_name: str) -> str:
    """Vector hexagonal brushed-chrome 'S' emblem echoing the user's avatar."""
    return f"""
  <g transform="translate({cx},{cy}) scale({scale})">
    <!-- Outer halo -->
    <circle cx="0" cy="0" r="88" fill="url(#{uid}-halo)" />
    <!-- Rotating segmented orbit ring -->
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="38s" repeatCount="indefinite" />
      <circle cx="0" cy="0" r="76" fill="none" stroke="{t['accent']}" stroke-width="1.3" stroke-dasharray="14 10 4 10" opacity="0.72" />
      <circle cx="0" cy="-76" r="3" fill="{t['cyan']}" />
      <circle cx="65.8" cy="38" r="2.2" fill="{t['accent_soft']}" />
      <circle cx="-65.8" cy="38" r="2.2" fill="{t['accent']}" />
    </g>
    <!-- Crisp violet ring mirroring avatar -->
    <circle cx="0" cy="0" r="64" fill="{'#070511' if theme_name == 'dark' else '#130E28'}" stroke="url(#{uid}-ring)" stroke-width="2.6" />
    <circle cx="0" cy="0" r="59" fill="none" stroke="{'#C084FC' if theme_name == 'dark' else '#A78BFA'}" stroke-width="0.7" opacity="0.42" />

    <!-- Subtle inner circuit arcs -->
    <path d="M -52 -14 L -38 -14 L -32 -20" fill="none" stroke="#A855F7" stroke-width="1" opacity="0.4" />
    <path d="M 52 14 L 38 14 L 32 20" fill="none" stroke="#22D3EE" stroke-width="1" opacity="0.42" />

    <!-- Geometric hexagonal 3D 'S' monogram (two beveled interlocking ribbons) -->
    <g filter="url(#{uid}-s-glow)">
      <!-- Depth extrusion shadow -->
      <path d="M 28 -33 L -4 -47 L -31 -29 L -31 -4 L 18 19 L 18 28 L -4 37 L -28 24"
            fill="none" stroke="#6D28D9" stroke-width="14" stroke-linejoin="miter" stroke-linecap="square" opacity="0.58" transform="translate(-3,3)" />
      <!-- Upper chrome ribbon -->
      <path d="M 27 -27 L 2 -42 L -25 -26 L -25 -5 L 22 16"
            fill="none" stroke="url(#{uid}-emblem-chrome)" stroke-width="11" stroke-linejoin="bevel" stroke-linecap="butt" />
      <!-- Inner neon seam highlight -->
      <path d="M 27 -27 L 2 -42 L -25 -26 L -25 -5 L 22 16"
            fill="none" stroke="#C084FC" stroke-width="1.3" stroke-linejoin="bevel" opacity="0.88" />
      <!-- Lower chrome ribbon -->
      <path d="M -27 27 L -2 42 L 25 26 L 25 5 L -22 -16"
            fill="none" stroke="url(#{uid}-emblem-chrome-rev)" stroke-width="11" stroke-linejoin="bevel" stroke-linecap="butt" />
      <!-- Break gap for crisp interlocking geometry -->
      <line x1="-22" y1="-16" x2="22" y2="16" stroke="{'#070511' if theme_name == 'dark' else '#130E28'}" stroke-width="2.6" />
      <!-- Specular edge on lower ribbon -->
      <path d="M -27 27 L -2 42 L 25 26 L 25 5 L -22 -16"
            fill="none" stroke="#22D3EE" stroke-width="1.1" stroke-linejoin="bevel" opacity="0.68" />
    </g>
    <!-- Live center pulse bar mirroring avatar underline -->
    <rect x="-12" y="49" width="24" height="2.6" rx="1.3" fill="#A855F7">
      <animate attributeName="opacity" values="0.55;1;0.55" dur="2.8s" repeatCount="indefinite" />
    </rect>
  </g>
"""


def render_hero(stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"hero-{theme_name}"
    w, h = 1200, 336

    # Right-side PCB circuit traces (with animated signal packets)
    traces = [
        ("M 920 62 L 995 62 L 1028 95 L 1110 95 L 1140 65 L 1190 65", t["accent"], 4.2, 0.0),
        ("M 945 112 L 1005 112 L 1040 147 L 1135 147 L 1165 117 L 1195 117", t["cyan"], 5.0, 1.1),
        ("M 915 168 L 990 168 L 1025 203 L 1105 203 L 1148 160 L 1195 160", t["accent_soft"], 4.6, 2.0),
        ("M 960 228 L 1030 228 L 1068 266 L 1152 266 L 1185 233", t["accent"], 5.4, 0.6),
        ("M 990 278 L 1052 278 L 1085 245 L 1168 245", t["cyan"], 4.0, 2.6),
        ("M 1035 40 L 1070 40 L 1096 66 L 1190 66", t["indigo"], 6.0, 1.8),
    ]
    trace_svg = []
    nodes_svg = []
    for idx, (d, col, dur, begin) in enumerate(traces):
        trace_svg.append(
            f'<path id="{uid}-tr-{idx}" d="{d}" fill="none" stroke="{col}" stroke-width="1.3" opacity="{t["trace_opacity"]}" stroke-linecap="round" stroke-linejoin="round" />'
        )
        trace_svg.append(
            f'<circle r="2.7" fill="{col}" opacity="0.95">'
            f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{d}" />'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" />'
            f"</circle>"
        )
    chip_nodes = [
        (920, 62, t["accent"]), (1110, 95, t["accent_soft"]), (945, 112, t["cyan"]),
        (1135, 147, t["cyan"]), (915, 168, t["accent_soft"]), (1025, 203, t["accent"]),
        (960, 228, t["accent"]), (1068, 266, t["cyan"]), (1096, 66, t["indigo"]),
        (1148, 160, t["accent_soft"]), (990, 278, t["cyan"]), (1152, 266, t["accent"]),
    ]
    for i, (nx, ny, nc) in enumerate(chip_nodes):
        nodes_svg.append(
            f'<circle cx="{nx}" cy="{ny}" r="4.2" fill="{t["card"]}" stroke="{nc}" stroke-width="1.5" opacity="0.85" />'
            f'<circle cx="{nx}" cy="{ny}" r="1.6" fill="{nc}" opacity="0.9">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="{2.4 + (i % 4) * 0.6:.1f}s" begin="{(i * 0.27):.2f}s" repeatCount="indefinite" />'
            f"</circle>"
        )

    # Subtle binary/tech glyph column on the far left (echoing avatar's left side)
    glyph_lines = [
        "01010011 01010101",
        "SYS.INIT // 2017",
        "PY · PHP · MQL5",
        "DART · KT · SQL",
        "01000100 01001110",
        "AI.AGENTS :: ON",
        "RISK.ENGINE.V1",
        "PACKAGIST.LIVE",
        "01000001 01010010",
    ]
    glyph_svg = "".join(
        f'<text x="28" y="{66 + i * 26}" font-family="{FONT_MONO}" font-size="10.5" '
        f'fill="{t["accent_soft"]}" opacity="{0.13 + (i % 3) * 0.04:.2f}" letter-spacing="1.4">{esc(line)}</text>'
        for i, line in enumerate(glyph_lines)
    )

    # Right panel margin inside hero — dynamic pill widths
    pill_specs = [
        (f"Since {stats['created_year']}", t["accent"]),
        (f"{stats['public_repos']} Public Repos", t["cyan"]),
        (f"{stats['releases']} Shipped Releases", t["emerald"]),
        (f"{WEBSITE}", t["accent_soft"]),
    ]
    px = 338
    pill_chunks = []
    for label, pc in pill_specs:
        pw = round(len(label) * 7.2 + 44)
        pill_chunks.append(
            f'<g transform="translate({px}, 256)">'
            f'<rect width="{pw}" height="28" rx="14" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1" />'
            f'<circle cx="14" cy="14" r="3.2" fill="{pc}" />'
            f'<text x="26" y="18.2" font-family="{FONT_MONO}" font-size="11.2" font-weight="500" fill="{t["text_sub"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += pw + 11
    pills_svg = "".join(pill_chunks)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{DISPLAY_HANDLE} — {FULL_NAME}">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_top']}" />
      <stop offset="52%" stop-color="{t['bg_mid']}" />
      <stop offset="100%" stop-color="{t['bg_bot']}" />
    </linearGradient>
    <radialGradient id="{uid}-aura-l" cx="18%" cy="50%" r="36%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="60%" stop-color="{t['accent_deep']}" stop-opacity="{t['glow_soft']}" />
      <stop offset="100%" stop-color="{t['bg_top']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="{uid}-aura-r" cx="88%" cy="35%" r="34%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_soft']}" />
      <stop offset="100%" stop-color="{t['bg_bot']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="{uid}-halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.34" />
      <stop offset="70%" stop-color="{t['accent_deep']}" stop-opacity="0.08" />
      <stop offset="100%" stop-color="{t['accent_deep']}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="{uid}-ring" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent_soft']}" />
      <stop offset="50%" stop-color="{t['accent_deep']}" />
      <stop offset="100%" stop-color="{t['cyan']}" />
    </linearGradient>
    <linearGradient id="{uid}-chrome" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['chrome_hi']}" />
      <stop offset="55%" stop-color="{t['chrome_mid']}" />
      <stop offset="100%" stop-color="{t['chrome_lo']}" />
    </linearGradient>
    <linearGradient id="{uid}-chrome-rev" x1="100%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="{t['chrome_hi']}" />
      <stop offset="60%" stop-color="{t['chrome_mid']}" />
      <stop offset="100%" stop-color="{t['chrome_lo']}" />
    </linearGradient>
    <linearGradient id="{uid}-emblem-chrome" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="55%" stop-color="#CBD5E1" />
      <stop offset="100%" stop-color="#7D8BA1" />
    </linearGradient>
    <linearGradient id="{uid}-emblem-chrome-rev" x1="100%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="60%" stop-color="#CBD5E1" />
      <stop offset="100%" stop-color="#7D8BA1" />
    </linearGradient>
    <linearGradient id="{uid}-sudo" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent_soft']}" />
      <stop offset="100%" stop-color="{t['accent_deep']}" />
    </linearGradient>
    <linearGradient id="{uid}-border" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.65" />
      <stop offset="50%" stop-color="{t['card_border']}" stop-opacity="0.95" />
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0.65" />
    </linearGradient>
    <filter id="{uid}-s-glow" x="-40%" y="-40%" width="180%" height="180%">
      <feDropShadow dx="0" dy="0" stdDeviation="4" flood-color="{t['accent']}" flood-opacity="0.55" />
    </filter>
    <clipPath id="{uid}-clip">
      <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="20" />
    </clipPath>
    <pattern id="{uid}-dots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t['grid_line']}" />
    </pattern>
  </defs>

  <g clip-path="url(#{uid}-clip)">
    <!-- Canvas & glows -->
    <rect width="{w}" height="{h}" fill="url(#{uid}-bg)" />
    <rect width="{w}" height="{h}" fill="url(#{uid}-dots)" opacity="0.72" />
    <rect width="{w}" height="{h}" fill="url(#{uid}-aura-l)" />
    <rect width="{w}" height="{h}" fill="url(#{uid}-aura-r)" />

    <!-- Subtle top horizon sheen -->
    <line x1="120" y1="1.5" x2="1080" y2="1.5" stroke="{t['accent_soft']}" stroke-width="1.5" opacity="0.55" />

    <!-- Far-left monospace texture -->
    {glyph_svg}

    <!-- Right-side animated circuit network -->
    <g>{''.join(trace_svg)}</g>
    <g>{''.join(nodes_svg)}</g>

    <!-- Hexagonal S monogram emblem -->
    {hex_s_emblem(218, 168, 1.04, t, uid, theme_name)}

    <!-- Status eyebrow pill -->
    <g transform="translate(338, 62)">
      <rect width="348" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1" />
      <circle cx="16" cy="14" r="4" fill="{t['emerald']}">
        <animate attributeName="opacity" values="1;0.35;1" dur="2.1s" repeatCount="indefinite" />
      </circle>
      <circle cx="16" cy="14" r="7" fill="none" stroke="{t['emerald']}" stroke-width="1" opacity="0.5">
        <animate attributeName="r" values="4;10" dur="2.1s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.7;0" dur="2.1s" repeatCount="indefinite" />
      </circle>
      <text x="30" y="18.2" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.2" fill="{t['accent_soft']}">ONLINE · {LOCATION} · OPEN TO COLLAB</text>
    </g>

    <!-- Main display wordmark matching avatar -->
    <text x="336" y="158" font-family="{FONT_SANS}" font-size="60" font-weight="800" letter-spacing="-1.6">
      <tspan fill="url(#{uid}-sudo)">Sudo</tspan><tspan fill="url(#{uid}-chrome)">ShayanNA</tspan>
    </text>

    <!-- Full name + Role tagline -->
    <text x="339" y="196" font-family="{FONT_SANS}" font-size="18.5" font-weight="600" fill="{t['text']}" letter-spacing="0.1">
      {FULL_NAME}  <tspan fill="{t['accent']}" font-weight="400">/</tspan>  <tspan fill="{t['text_sub']}" font-weight="500">Software &amp; Systems Engineer</tspan>
    </text>
    <text x="339" y="226" font-family="{FONT_SANS}" font-size="14.5" fill="{t['text_muted']}">
      Full-Stack Web · AI Automation &amp; Voice Agents · Quantitative Trading Tools · Flutter &amp; Kotlin
    </text>

    <!-- Bottom floating badges -->
    {pills_svg}

    <!-- Subtle animated sheen line -->
    <rect x="-260" y="0" width="180" height="{h}" fill="url(#{uid}-aura-r)" opacity="0.12" transform="skewX(-24)">
      <animate attributeName="x" values="-300;1600" dur="9s" repeatCount="indefinite" />
    </rect>
  </g>

  <!-- Outer luminous border -->
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="20" fill="none" stroke="url(#{uid}-border)" stroke-width="1.5" />
</svg>
"""


def render_manifest(stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"man-{theme_name}"
    w, h = 1200, 300

    rows = [
        ("handle", f'"{DISPLAY_HANDLE}"  // @{USERNAME}', t["cyan"]),
        ("focus", '"Production Web, AI Bots &amp; Trading Systems"', t["cyan"]),
        ("location", '"Tehran, Iran  (UTC+03:30)"', t["cyan"]),
        ("since", f'"{stats["created_year"]}  →  {stats["years_active"]}+ years shipping software"', t["amber"]),
        ("teaching", '"Semnan University &amp; Mahryar Institute"', t["cyan"]),
        ("philosophy", '"Ship clean, fast tools that solve real friction"', t["accent_soft"]),
        ("available", "true  # open to ambitious collaborations", t["emerald"]),
    ]
    term_lines = []
    for i, (k, v, vc) in enumerate(rows):
        y = 114 + i * 24
        term_lines.append(
            f'<text x="48" y="{y}" font-family="{FONT_MONO}" font-size="12.5" fill="{t["accent_soft"]}">{k:<11}</text>'
            f'<text x="142" y="{y}" font-family="{FONT_MONO}" font-size="12.5" fill="{t["text_dim"]}">:</text>'
            f'<text x="160" y="{y}" font-family="{FONT_MONO}" font-size="12.5" fill="{vc}">{v}</text>'
        )

    # Right panel: 4-Pillar Engineering Constellation
    cx, cy = 946, 166
    domains = [
        (786, 98, "WEB & APIS", "PHP · WordPress · JS", t["accent"], "01"),
        (1106, 98, "AI & BOTS", "Python · Whisper · LLM", t["cyan"], "02"),
        (786, 234, "FINTECH / MT5", "MQL5 · MQL4 · Risk HUD", t["emerald"], "03"),
        (1106, 234, "MOBILE & APPS", "Flutter · Kotlin · Qt", t["amber"], "04"),
    ]
    edges_svg = []
    nodes_svg = []
    for idx, (dx, dy, title, sub, col, num) in enumerate(domains):
        path_d = f"M {cx} {cy} L {dx} {dy}"
        edges_svg.append(
            f'<path d="{path_d}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="4 4" opacity="0.52" />'
            f'<circle r="2.6" fill="{col}">'
            f'<animateMotion dur="{2.8 + idx * 0.45:.2f}s" begin="{idx * 0.5:.2f}s" repeatCount="indefinite" path="{path_d}" />'
            f"</circle>"
        )
        bx = dx - 92
        by = dy - 33
        nodes_svg.append(
            f'<g transform="translate({bx},{by})">'
            f'<rect width="184" height="66" rx="12" fill="{t["card_alt"]}" stroke="{t["card_border"]}" stroke-width="1.2" />'
            f'<rect x="0" y="14" width="3.5" height="38" rx="1.75" fill="{col}" />'
            f'<text x="15" y="25" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1" fill="{col}">{num}</text>'
            f'<text x="36" y="25" font-family="{FONT_SANS}" font-size="12.5" font-weight="700" fill="{t["text"]}" letter-spacing="0.4">{esc(title)}</text>'
            f'<text x="15" y="48" font-family="{FONT_MONO}" font-size="10.8" fill="{t["text_muted"]}">{esc(sub)}</text>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Identity Terminal and Core Engineering Domains">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card']}" />
      <stop offset="100%" stop-color="{t['bg_mid']}" />
    </linearGradient>
    <radialGradient id="{uid}-core-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.32" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0" />
    </radialGradient>
  </defs>

  <!-- Left: Glassmorphic Terminal Card -->
  <g>
    <rect x="1" y="1" width="664" height="{h - 2}" rx="18" fill="url(#{uid}-bg)" stroke="{t['term_border']}" stroke-width="1.3" />
    <!-- Titlebar -->
    <path d="M 1 19 Q 1 1 19 1 L 647 1 Q 665 1 665 19 L 665 40 L 1 40 Z" fill="{t['terminal_bar']}" />
    <line x1="1" y1="40" x2="665" y2="40" stroke="{t['divider']}" stroke-width="1" />
    <circle cx="24" cy="20.5" r="5.5" fill="{t['dot_red']}" />
    <circle cx="43" cy="20.5" r="5.5" fill="{t['dot_yel']}" />
    <circle cx="62" cy="20.5" r="5.5" fill="{t['dot_grn']}" />
    <text x="333" y="24.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_dim']}">shayan@devshayan — ~/identity.yml</text>

    <!-- Prompt -->
    <text x="28" y="76" font-family="{FONT_MONO}" font-size="13"><tspan font-weight="600" fill="{t['emerald']}">sudo@devshayan</tspan><tspan fill="{t['text_dim']}">:</tspan><tspan fill="{t['accent_soft']}">~</tspan><tspan fill="{t['text_sub']}">$ cat identity.yml</tspan></text>

    <!-- Key/value lines -->
    {''.join(term_lines)}

    <!-- Prompt cursor -->
    <text x="28" y="282" font-family="{FONT_MONO}" font-size="12.5" fill="{t['emerald']}">❯</text>
    <rect x="44" y="269" width="8.5" height="15" rx="1.5" fill="{t['accent']}">
      <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite" />
    </rect>
  </g>

  <!-- Right: 4-Pillar Engineering Constellation -->
  <g>
    <rect x="688" y="1" width="511" height="{h - 2}" rx="18" fill="url(#{uid}-bg)" stroke="{t['card_border']}" stroke-width="1.3" />
    <text x="712" y="34" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.6" fill="{t['accent_soft']}">CORE ARCHITECTURE</text>
    <text x="1175" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">4 PILLARS</text>
    <line x1="712" y1="46" x2="1175" y2="46" stroke="{t['divider']}" stroke-width="1" />

    <!-- Glow & edges -->
    <circle cx="{cx}" cy="{cy}" r="68" fill="url(#{uid}-core-glow)" />
    <g>{''.join(edges_svg)}</g>

    <!-- Center core hexagon -->
    <polygon points="{cx},{cy-27} {cx+24},{cy-13.5} {cx+24},{cy+13.5} {cx},{cy+27} {cx-24},{cy+13.5} {cx-24},{cy-13.5}"
             fill="{t['pill_bg']}" stroke="{t['accent']}" stroke-width="1.8" />
    <text x="{cx}" y="{cy+6}" text-anchor="middle" font-family="{FONT_SANS}" font-size="17" font-weight="800" fill="{t['text']}">S</text>

    <!-- Domain cards -->
    <g>{''.join(nodes_svg)}</g>
  </g>
</svg>
"""


def build_smooth_path(points: list[tuple[float, float]]) -> str:
    if not points:
        return ""
    if len(points) == 1:
        x, y = points[0]
        return f"M {x:.1f} {y:.1f}"
    parts = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
    for i in range(1, len(points)):
        x0, y0 = points[i - 1]
        x1, y1 = points[i]
        mx = (x0 + x1) / 2.0
        parts.append(f"C {mx:.1f} {y0:.1f}, {mx:.1f} {y1:.1f}, {x1:.1f} {y1:.1f}")
    return " ".join(parts)


def render_telemetry(stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"tel-{theme_name}"
    w, h = 1200, 326

    # Top KPI tiles
    yoy_badge = ""
    if stats["prev_year_total"] and stats["prev_year_total"] > 0 and stats["curr_year_total"] > stats["prev_year_total"]:
        pct = round(((stats["curr_year_total"] - stats["prev_year_total"]) / stats["prev_year_total"]) * 100)
        yoy_badge = f"+{pct:,}% YoY" if pct < 9999 else f"{round(stats['curr_year_total']/stats['prev_year_total'])}× YoY"

    kpis = [
        ("PUBLIC STARS", f"{stats['total_stars']:,}", f"Across {stats['public_repos']} public repos", t["amber"], "★"),
        ("SHIPPED RELEASES", f"{stats['releases']:,}", f"{stats['live_sites']} live docs / demos", t["cyan"], "◆"),
        (f"{stats['curr_year']} CONTRIBUTIONS", f"{stats['curr_year_total']:,}", yoy_badge or f"{stats['commits']} commits · {stats['prs']} PRs", t["emerald"], "▲"),
        ("BUILDER TENURE", f"{stats['years_active']}+ yrs", f"On GitHub since {stats['created_year']}", t["accent_soft"], "●"),
    ]
    kpi_svg = []
    tile_w = 278
    gap = 16
    start_x = 20
    for i, (label, val, sub, col, sym) in enumerate(kpis):
        tx = start_x + i * (tile_w + gap)
        kpi_svg.append(
            f'<g transform="translate({tx}, 52)">'
            f'<rect width="{tile_w}" height="88" rx="14" fill="{t["card_alt"]}" stroke="{t["card_border"]}" stroke-width="1.2" />'
            f'<rect x="16" y="0" width="48" height="2.6" rx="1.3" fill="{col}" opacity="0.85" />'
            f'<text x="18" y="26" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="1.2" fill="{t["text_muted"]}">{esc(label)}</text>'
            f'<text x="{tile_w - 18}" y="27" text-anchor="end" font-family="{FONT_SANS}" font-size="13" fill="{col}">{sym}</text>'
            f'<text x="18" y="61" font-family="{FONT_SANS}" font-size="30" font-weight="800" fill="{t["text"]}" letter-spacing="-0.8">{esc(val)}</text>'
            f'<text x="{tile_w - 18}" y="76" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t["text_dim"]}">{esc(sub)}</text>'
            f"</g>"
        )

    # Bottom-left: Public Language DNA segmented bar + 2-column breakdown
    langs = stats["languages"]
    bar_x, bar_y, bar_w, bar_h = 34, 198, 520, 14
    seg_svg = []
    cur_x = bar_x
    total_pct = sum(l["pct"] for l in langs) or 100.0
    for idx, l in enumerate(langs):
        sw = max(4.0, (l["pct"] / total_pct) * bar_w)
        if idx == len(langs) - 1:
            sw = max(0.0, (bar_x + bar_w) - cur_x)
        seg_svg.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{sw:.1f}" height="{bar_h}" fill="{l["color"]}" opacity="0.92" />'
        )
        cur_x += sw

    legend_svg = []
    for i, l in enumerate(langs):
        col_i = i % 2
        row_i = i // 2
        lx = 34 + col_i * 268
        ly = 232 + row_i * 21
        legend_svg.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="4.3" fill="{l["color"]}" />'
            f'<text x="{lx + 18}" y="{ly}" font-family="{FONT_SANS}" font-size="12" font-weight="600" fill="{t["text_sub"]}">{esc(l["name"])}</text>'
            f'<text x="{lx + 240}" y="{ly}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" fill="{t["text_muted"]}">{l["pct"]:.1f}%</text>'
        )

    # Bottom-right: 52-week contribution velocity curve
    weekly = stats["weekly_totals"] or [0] * 12
    # Group into 26 bi-weekly points for silky curve readability
    grouped = []
    step = max(1, len(weekly) // 26)
    for i in range(0, len(weekly), step):
        grouped.append(sum(weekly[i:i + step]))
    if len(grouped) < 2:
        grouped = [0, 1]
    max_v = max(grouped) or 1

    sx, sy, sw_c, sh_c = 618, 198, 548, 86
    pts = []
    for i, v in enumerate(grouped):
        px = sx + (i / (len(grouped) - 1)) * sw_c
        py = sy + sh_c - (v / max_v) * (sh_c - 10)
        pts.append((px, py))
    line_d = build_smooth_path(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {sy + sh_c:.1f} L {pts[0][0]:.1f} {sy + sh_c:.1f} Z"
    peak_i = max(range(len(grouped)), key=lambda i: grouped[i])
    pk_x, pk_y = pts[peak_i]
    end_x, end_y = pts[-1]

    # Subtle horizontal guide lines
    guides = "".join(
        f'<line x1="{sx}" y1="{sy + sh_c * f:.1f}" x2="{sx + sw_c}" y2="{sy + sh_c * f:.1f}" '
        f'stroke="{t["grid_line"]}" stroke-width="1" stroke-dasharray="3 4" />'
        for f in (0.0, 0.5, 1.0)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Live GitHub Telemetry">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card']}" />
      <stop offset="100%" stop-color="{t['bg_mid']}" />
    </linearGradient>
    <linearGradient id="{uid}-spark-stroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent_deep']}" />
      <stop offset="55%" stop-color="{t['accent']}" />
      <stop offset="100%" stop-color="{t['cyan']}" />
    </linearGradient>
    <linearGradient id="{uid}-spark-fill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['spark_fill_op']}" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="{uid}-bar-clip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" />
    </clipPath>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#{uid}-bg)" stroke="{t['card_border']}" stroke-width="1.3" />

  <!-- Header -->
  <circle cx="28" cy="27" r="4" fill="{t['emerald']}">
    <animate attributeName="opacity" values="1;0.4;1" dur="2.2s" repeatCount="indefinite" />
  </circle>
  <text x="40" y="31" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{t['accent_soft']}">LIVE TELEMETRY</text>
  <text x="190" y="31" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">public repositories · refreshed automatically</text>
  <text x="{w - 22}" y="31" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">Updated {esc(stats['updated_short'])}</text>

  <!-- KPI row -->
  {''.join(kpi_svg)}

  <!-- Bottom Left: Language DNA -->
  <rect x="20" y="156" width="552" height="150" rx="14" fill="{t['card_alt']}" stroke="{t['card_border']}" stroke-width="1.1" />
  <text x="34" y="182" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="1.4" fill="{t['accent_soft']}">LANGUAGE DNA</text>
  <text x="556" y="182" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['text_dim']}">by public codebase weight</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" fill="{t['empty_cell']}" />
  <g clip-path="url(#{uid}-bar-clip)">{''.join(seg_svg)}</g>
  {''.join(legend_svg)}

  <!-- Bottom Right: 52-Week Velocity -->
  <rect x="596" y="156" width="584" height="150" rx="14" fill="{t['card_alt']}" stroke="{t['card_border']}" stroke-width="1.1" />
  <text x="618" y="182" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="1.4" fill="{t['cyan']}">ACTIVITY PULSE</text>
  <text x="1164" y="182" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['text_dim']}">{stats['commits']} commits · {stats['prs']} PRs · {stats['issues']} issues</text>
  {guides}
  <path d="{area_d}" fill="url(#{uid}-spark-fill)" />
  <path d="{line_d}" fill="none" stroke="url(#{uid}-spark-stroke)" stroke-width="2.5" stroke-linecap="round" />
  <!-- Peak marker -->
  <circle cx="{pk_x:.1f}" cy="{pk_y:.1f}" r="4.2" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="2" />
  <text x="{pk_x:.1f}" y="{max(194, pk_y - 9):.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['cyan']}">peak</text>
  <!-- Live endpoint dot -->
  <circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="4.5" fill="{t['cyan']}" />
  <circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="6" fill="none" stroke="{t['cyan']}" stroke-width="1.2">
    <animate attributeName="r" values="4.5;12" dur="2s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0.85;0" dur="2s" repeatCount="indefinite" />
  </circle>
  <text x="{sx}" y="298" font-family="{FONT_MONO}" font-size="9.8" fill="{t['text_dim']}">52 weeks ago</text>
  <text x="{sx + sw_c}" y="298" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="{t['text_dim']}">now</text>
</svg>
"""


def heat_level(count: int, max_count: int) -> int:
    if count <= 0:
        return 0
    if max_count <= 4:
        return min(4, count)
    ratio = count / max_count
    if ratio < 0.14:
        return 1
    if ratio < 0.34:
        return 2
    if ratio < 0.62:
        return 3
    return 4


def render_galaxy(stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"gal-{theme_name}"
    w, h = 1200, 260

    weeks = stats["weeks"][-53:]
    num_weeks = len(weeks)
    cell = 15.0
    gap = 5.4
    pitch = cell + gap
    grid_w = num_weeks * pitch - gap
    gx = (w - grid_w) / 2.0 + 18
    gy = 78

    max_count = max(
        (int(d["contributionCount"]) for wk in weeks for d in wk["contributionDays"]),
        default=1,
    )

    # Month labels (skip if less than 3 weeks from previous label)
    month_labels = []
    last_month = ""
    last_wi = -10
    for wi, wk in enumerate(weeks):
        days = wk.get("contributionDays", [])
        if not days:
            continue
        iso = days[0]["date"]
        try:
            m = dt.date.fromisoformat(iso[:10]).strftime("%b")
        except ValueError:
            continue
        if m != last_month and wi < num_weeks - 2 and (wi - last_wi) >= 3:
            last_month = m
            last_wi = wi
            mx = gx + wi * pitch
            month_labels.append(
                f'<text x="{mx:.1f}" y="{gy - 11}" font-family="{FONT_MONO}" font-size="10.2" fill="{t["text_dim"]}">{m}</text>'
            )

    # Weekday labels
    day_labels = "".join(
        f'<text x="{gx - 12:.1f}" y="{gy + row * pitch + 11.5:.1f}" text-anchor="end" '
        f'font-family="{FONT_MONO}" font-size="9.6" fill="{t["text_dim"]}">{lbl}</text>'
        for row, lbl in ((1, "Mon"), (3, "Wed"), (5, "Fri"))
    )

    # Cells with subtle diagonal alive wave on active tiles
    cells_svg = []
    for wi, wk in enumerate(weeks):
        for d in wk.get("contributionDays", []):
            wd = int(d.get("weekday", 0))
            cnt = int(d.get("contributionCount", 0))
            lvl = heat_level(cnt, max_count)
            cx = gx + wi * pitch
            cy = gy + wd * pitch
            fill = t["heat"][lvl]
            stroke = f' stroke="{t["accent_soft"]}" stroke-width="0.6" stroke-opacity="0.45"' if lvl >= 3 else ""
            title = f"<title>{esc(d.get('date', ''))}: {cnt} contributions</title>"
            if lvl >= 1:
                delay = (wi * 0.09 + wd * 0.14) % 4.5
                cells_svg.append(
                    f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="4" '
                    f'fill="{fill}"{stroke} opacity="0.92">'
                    f'<animate attributeName="opacity" values="0.72;1;0.72" dur="4.2s" begin="{delay:.2f}s" repeatCount="indefinite" />'
                    f"{title}</rect>"
                )
            else:
                cells_svg.append(
                    f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="4" fill="{fill}">{title}</rect>'
                )

    # Legend
    lx = gx + grid_w - 118
    ly = 232
    legend = [
        f'<text x="{lx - 8:.1f}" y="{ly + 10.5}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.6" fill="{t["text_dim"]}">Less</text>'
    ]
    for i, c in enumerate(t["heat"]):
        legend.append(
            f'<rect x="{lx + i * 16:.1f}" y="{ly}" width="12" height="12" rx="3" fill="{c}" />'
        )
    legend.append(
        f'<text x="{lx + 84:.1f}" y="{ly + 10.5}" font-family="{FONT_MONO}" font-size="9.6" fill="{t["text_dim"]}">More</text>'
    )

    peak_lbl = f"{stats['peak_count']} ({fmt_short_date(stats['peak_date'])})" if stats["peak_count"] else "—"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Ultraviolet Contribution Matrix">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card']}" />
      <stop offset="100%" stop-color="{t['bg_mid']}" />
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#{uid}-bg)" stroke="{t['card_border']}" stroke-width="1.3" />

  <!-- Header -->
  <text x="26" y="34" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{t['accent_soft']}">CONTRIBUTION SPECTRUM</text>
  <text x="242" y="34" font-family="{FONT_SANS}" font-size="13" font-weight="600" fill="{t['text']}">{stats['rolling_total']:,} <tspan fill="{t['text_muted']}" font-weight="400">in the past 12 months</tspan></text>

  <!-- Right stat chips -->
  <g transform="translate(724, 15)">
    <rect width="144" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1" />
    <text x="72" y="18.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{t['cyan']}">Peak: {esc(peak_lbl)}</text>
  </g>
  <g transform="translate(878, 15)">
    <rect width="144" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1" />
    <text x="72" y="18.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{t['accent_soft']}">Active: {stats['active_days']} days</text>
  </g>
  <g transform="translate(1032, 15)">
    <rect width="144" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1" />
    <text x="72" y="18.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" fill="{t['emerald']}">Streak: {stats['best_streak']}d best</text>
  </g>

  <line x1="26" y1="50" x2="{w - 26}" y2="50" stroke="{t['divider']}" stroke-width="1" />

  <!-- Matrix -->
  {''.join(month_labels)}
  {day_labels}
  {''.join(cells_svg)}

  <!-- Footer caption & legend -->
  <text x="26" y="242" font-family="{FONT_MONO}" font-size="10" fill="{t['text_dim']}">{USERNAME} · ultraviolet wave matrix</text>
  {''.join(legend)}
</svg>
"""


def project_icon_svg(icon_name: str, color: str) -> str:
    if icon_name == "bolt":
        return f'<path d="M 15 5 L 6 17 L 13 17 L 11 26 L 21 13 L 14 13 Z" fill="{color}" fill-opacity="0.22" stroke="{color}" stroke-width="1.7" stroke-linejoin="round" />'
    if icon_name == "wave":
        return (
            f'<rect x="4" y="12" width="3" height="8" rx="1.5" fill="{color}" />'
            f'<rect x="9.5" y="7" width="3" height="18" rx="1.5" fill="{color}" />'
            f'<rect x="15" y="10" width="3" height="12" rx="1.5" fill="{color}" />'
            f'<rect x="20.5" y="5" width="3" height="22" rx="1.5" fill="{color}" />'
        )
    if icon_name == "candles":
        return (
            f'<line x1="8" y1="5" x2="8" y2="26" stroke="{color}" stroke-width="1.5" />'
            f'<rect x="5" y="10" width="6" height="10" rx="1.5" fill="{color}" fill-opacity="0.35" stroke="{color}" stroke-width="1.4" />'
            f'<line x1="16" y1="4" x2="16" y2="24" stroke="{color}" stroke-width="1.5" />'
            f'<rect x="13" y="8" width="6" height="11" rx="1.5" fill="{color}" />'
            f'<line x1="23" y1="9" x2="23" y2="26" stroke="{color}" stroke-width="1.5" />'
            f'<rect x="20" y="13" width="6" height="8" rx="1.5" fill="{color}" fill-opacity="0.35" stroke="{color}" stroke-width="1.4" />'
        )
    if icon_name == "shield":
        return (
            f'<path d="M 14 4 L 24 8 V 15 C 24 21 19.5 24.8 14 27 C 8.5 24.8 4 21 4 15 V 8 Z" '
            f'fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="1.7" stroke-linejoin="round" />'
            f'<path d="M 9.5 15.5 L 12.8 18.8 L 19 12" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />'
        )
    if icon_name == "braces":
        return (
            f'<text x="14" y="21.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="18" font-weight="700" fill="{color}">{{}}</text>'
        )
    # phone
    return (
        f'<rect x="7" y="4" width="14" height="23" rx="3" fill="{color}" fill-opacity="0.16" stroke="{color}" stroke-width="1.7" />'
        f'<path d="M 9.5 15.5 L 12 15.5 L 13.5 11.5 L 15.2 19 L 16.8 15.5 L 18.5 15.5" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />'
        f'<circle cx="14" cy="23.5" r="1.2" fill="{color}" />'
    )


def render_project_card(proj: dict[str, Any], repo_data: dict[str, Any] | None, theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"pc-{proj['slug']}-{theme_name}"
    w, h = 584, 186
    col = t[proj["accent_key"]]

    stars = int((repo_data or {}).get("stargazerCount") or 0)
    lang = ((repo_data or {}).get("primaryLanguage") or {}).get("name") or proj["tags"][0]
    lang_col = LANG_COLORS.get(lang, col)
    rel = ((repo_data or {}).get("latestRelease") or {}).get("tagName") or ""
    has_live = bool((repo_data or {}).get("homepageUrl"))

    rel_pill = ""
    if rel:
        rw = max(56, len(rel) * 7.6 + 18)
        rx = w - 22 - rw
        rel_pill = (
            f'<rect x="{rx:.1f}" y="20" width="{rw:.1f}" height="22" rx="11" fill="{t["pill_bg"]}" stroke="{col}" stroke-width="0.9" stroke-opacity="0.6" />'
            f'<text x="{rx + rw / 2:.1f}" y="34.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{col}">{esc(rel)}</text>'
        )

    # Tag pills
    tx = 22
    tag_svg = []
    for tag in proj["tags"]:
        tw = max(50, len(tag) * 6.9 + 20)
        tag_svg.append(
            f'<rect x="{tx}" y="142" width="{tw:.1f}" height="23" rx="6" fill="{t["pill_bg"]}" stroke="{t["card_border"]}" stroke-width="1" />'
            f'<text x="{tx + tw / 2:.1f}" y="157" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" fill="{t["text_sub"]}">{esc(tag)}</text>'
        )
        tx += tw + 8

    # Right bottom meta: dynamic spacing so star count never crowds lang dot or link pill
    meta_x = w - 22
    star_text = f"★ {stars}"
    star_w = len(star_text) * 7.8 + 4
    lang_dot_x = meta_x - star_w - 14
    homepage = (repo_data or {}).get("homepageUrl") or ""
    live_svg = ""
    if homepage:
        live_lbl = "PACKAGIST" if "packagist.org" in homepage else "LIVE"
        live_w = len(live_lbl) * 6.5 + 14
        live_txt_x = lang_dot_x - 18
        live_dot_x = live_txt_x - live_w + 10
        live_svg = (
            f'<circle cx="{live_dot_x:.1f}" cy="153.5" r="3" fill="{t["emerald"]}" />'
            f'<text x="{live_txt_x:.1f}" y="157" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" font-weight="600" fill="{t["emerald"]}">{live_lbl}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(proj['repo'])}">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card']}" />
      <stop offset="100%" stop-color="{t['card_alt']}" />
    </linearGradient>
    <radialGradient id="{uid}-corner" cx="100%" cy="0%" r="55%">
      <stop offset="0%" stop-color="{col}" stop-opacity="{t['glow_soft']}" />
      <stop offset="100%" stop-color="{col}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="{uid}-clip">
      <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" />
    </clipPath>
  </defs>

  <g clip-path="url(#{uid}-clip)">
    <rect width="{w}" height="{h}" fill="url(#{uid}-bg)" />
    <rect width="{w}" height="{h}" fill="url(#{uid}-corner)" />
    <!-- Top accent bar -->
    <rect x="0" y="0" width="{w}" height="2.6" fill="{col}" opacity="0.72" />

    <!-- Icon box -->
    <g transform="translate(22, 20)">
      <rect width="46" height="46" rx="12" fill="{t['pill_bg']}" stroke="{col}" stroke-width="1.2" stroke-opacity="0.55" />
      <g transform="translate(9, 8)">{project_icon_svg(proj['icon'], col)}</g>
    </g>

    <!-- Title + Category -->
    <text x="82" y="34" font-family="{FONT_MONO}" font-size="9.8" font-weight="700" letter-spacing="1.4" fill="{col}">{esc(proj['category'])}</text>
    <text x="82" y="59" font-family="{FONT_SANS}" font-size="22" font-weight="800" fill="{t['text']}" letter-spacing="-0.4">{esc(proj['repo'])}</text>

    <!-- Release pill -->
    {rel_pill}

    <!-- Pitch -->
    <text x="22" y="96" font-family="{FONT_SANS}" font-size="13.8" fill="{t['text_sub']}">{esc(proj['pitch_1'])}</text>
    <text x="22" y="117" font-family="{FONT_SANS}" font-size="13.8" fill="{t['text_sub']}">{esc(proj['pitch_2'])}</text>

    <line x1="22" y1="131" x2="{w - 22}" y2="131" stroke="{t['divider']}" stroke-width="1" />

    <!-- Tags -->
    {''.join(tag_svg)}

    <!-- Bottom-right metadata -->
    {live_svg}
    <circle cx="{lang_dot_x:.1f}" cy="153.5" r="3.6" fill="{lang_col}" />
    <text x="{meta_x}" y="157" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['amber']}">{esc(star_text)}</text>
  </g>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="none" stroke="{t['card_border']}" stroke-width="1.3" />
</svg>
"""


def render_stack(theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"stk-{theme_name}"
    w, h = 1200, 198

    groups = [
        ("LANGUAGES", t["accent_soft"], ["Python", "PHP", "Dart", "MQL5 / MQL4", "Kotlin", "JavaScript", "SQL"]),
        ("WEB & BACKEND", t["cyan"], ["WordPress", "Laravel / MVC", "Tailwind CSS", "REST APIs", "Composer", "MySQL"]),
        ("AI, BOTS & MEDIA", t["emerald"], ["aiogram / Telethon", "Faster-Whisper", "LLM Agents", "FFmpeg", "PySide6"]),
        ("TRADING & INFRA", t["amber"], ["MetaTrader 5", "Risk Systems", "Flutter", "Linux / systemd", "GitHub Actions", "Docker"]),
    ]

    col_w = 278
    gap = 16
    start_x = 20
    cards = []
    for i, (heading, col, items) in enumerate(groups):
        gx = start_x + i * (col_w + gap)
        px = 14
        py = 54
        pills = []
        for item in items:
            pw = len(item) * 6.9 + 24
            if px + pw > col_w - 10:
                px = 14
                py += 29
            pills.append(
                f'<rect x="{px}" y="{py}" width="{pw:.1f}" height="22" rx="6" fill="{t["pill_bg"]}" stroke="{t["card_border"]}" stroke-width="1" />'
                f'<circle cx="{px + 10}" cy="{py + 11}" r="2.6" fill="{col}" />'
                f'<text x="{px + 19}" y="{py + 14.5}" font-family="{FONT_MONO}" font-size="10.2" fill="{t["text_sub"]}">{esc(item)}</text>'
            )
            px += pw + 6

        cards.append(
            f'<g transform="translate({gx}, 44)">'
            f'<rect width="{col_w}" height="136" rx="14" fill="{t["card_alt"]}" stroke="{t["card_border"]}" stroke-width="1.1" />'
            f'<rect x="14" y="0" width="44" height="2.4" rx="1.2" fill="{col}" />'
            f'<text x="16" y="26" font-family="{FONT_MONO}" font-size="10.4" font-weight="700" letter-spacing="1.4" fill="{col}">{esc(heading)}</text>'
            f'<line x1="14" y1="36" x2="{col_w - 14}" y2="36" stroke="{t["divider"]}" stroke-width="1" />'
            f'{"".join(pills)}'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Technical Arsenal">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['card']}" />
      <stop offset="100%" stop-color="{t['bg_mid']}" />
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#{uid}-bg)" stroke="{t['card_border']}" stroke-width="1.3" />
  <text x="26" y="29" font-family="{FONT_MONO}" font-size="11.2" font-weight="700" letter-spacing="1.6" fill="{t['accent_soft']}">TECH ARSENAL</text>
  <text x="{w - 26}" y="29" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" fill="{t['text_dim']}">curated production stack</text>
  {''.join(cards)}
</svg>
"""


def render_footer(stats: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    uid = f"ftr-{theme_name}"
    w, h = 1200, 118
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Connect Footer">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['bg_top']}" />
      <stop offset="50%" stop-color="{t['card_alt']}" />
      <stop offset="100%" stop-color="{t['bg_top']}" />
    </linearGradient>
    <linearGradient id="{uid}-line" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0" />
      <stop offset="28%" stop-color="{t['accent']}" stop-opacity="0.7" />
      <stop offset="50%" stop-color="{t['cyan']}" stop-opacity="0.9" />
      <stop offset="72%" stop-color="{t['accent']}" stop-opacity="0.7" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0" />
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#{uid}-bg)" stroke="{t['card_border']}" stroke-width="1.2" />
  <line x1="60" y1="2" x2="{w - 60}" y2="2" stroke="url(#{uid}-line)" stroke-width="1.6" />

  <!-- Subtle symmetric circuit lines -->
  <path d="M 80 59 L 250 59 L 270 42 L 320 42" fill="none" stroke="{t['accent']}" stroke-width="1.1" opacity="0.35" />
  <path d="M 1120 59 L 950 59 L 930 42 L 880 42" fill="none" stroke="{t['cyan']}" stroke-width="1.1" opacity="0.35" />
  <circle cx="320" cy="42" r="2.8" fill="{t['accent']}" opacity="0.7" />
  <circle cx="880" cy="42" r="2.8" fill="{t['cyan']}" opacity="0.7" />

  <text x="{w / 2}" y="52" text-anchor="middle" font-family="{FONT_SANS}" font-size="19" font-weight="700" fill="{t['text']}" letter-spacing="-0.2">
    Let’s build something <tspan fill="{t['accent_soft']}">sharp</tspan>, <tspan fill="{t['cyan']}">fast</tspan> &amp; <tspan fill="{t['accent_soft']}">memorable</tspan>.
  </text>
  <text x="{w / 2}" y="82" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.2" fill="{t['text_dim']}">
    {DISPLAY_HANDLE} · {WEBSITE} · Auto-synced via GitHub Actions ({esc(stats['updated_utc'])})
  </text>
</svg>
"""


def write_svg(out_dir: Path, filename: str, content: str) -> None:
    path = out_dir / filename
    path.write_text(content.strip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate bespoke GitHub profile SVGs.")
    parser.add_argument("--input", type=Path, help="Read GraphQL snapshot JSON from file instead of API.")
    parser.add_argument("--output", type=Path, default=Path("assets"), help="Output directory for SVG files.")
    args = parser.parse_args()

    if args.input:
        raw = json.loads(args.input.read_text(encoding="utf-8-sig"))
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not token:
            print("ERROR: GITHUB_TOKEN is required when --input is not provided.", file=sys.stderr)
            return 1
        raw = fetch_github_data(token)

    stats = normalize_stats(raw)
    out_dir: Path = args.output
    out_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    for theme_name in ("dark", "light"):
        write_svg(out_dir, f"hero-{theme_name}.svg", render_hero(stats, theme_name))
        write_svg(out_dir, f"manifest-{theme_name}.svg", render_manifest(stats, theme_name))
        write_svg(out_dir, f"telemetry-{theme_name}.svg", render_telemetry(stats, theme_name))
        write_svg(out_dir, f"galaxy-{theme_name}.svg", render_galaxy(stats, theme_name))
        write_svg(out_dir, f"stack-{theme_name}.svg", render_stack(theme_name))
        write_svg(out_dir, f"footer-{theme_name}.svg", render_footer(stats, theme_name))
        count += 6
        for proj in FEATURED_PROJECTS:
            repo_data = stats["repo_map"].get(proj["repo"])
            write_svg(
                out_dir,
                f"card-{proj['slug']}-{theme_name}.svg",
                render_project_card(proj, repo_data, theme_name),
            )
            count += 1

    print(
        f"Generated {count} SVGs in {out_dir} "
        f"(repos={stats['public_repos']}, stars={stats['total_stars']}, "
        f"releases={stats['releases']}, rolling_1y={stats['rolling_total']})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
