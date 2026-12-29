#!/usr/bin/env python3
"""Build the weekly Chinese roundup ("每周提要") for the Horizon GitHub Pages site.

The script reads the last seven days of daily digests from the ``gh-pages``
checkout, asks the configured OpenAI-compatible model for a weekly overview,
themes and picks, then writes a Jekyll post (front matter ``weekly: true``) to
``_posts/``.  When the model is unavailable it falls back to a deterministic
recap so the weekly issue is still published.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Shanghai")
FRONT_MATTER_RE = re.compile(r"^---\n.*?\n---\n", re.DOTALL)
ITEM_HEADING_RE = re.compile(
    r"^### \[(?P<title>.+?)\]\((?P<url>https?://[^\s)]+)\)\s*⭐️\s*(?P<score>\d+(?:\.\d+)?)/10\s*$"
)
BASEURL_RE = re.compile(r"^baseurl:\s*[\"']?([^\"'\n#]*)[\"']?", re.MULTILINE)
SOURCE_LINE_RE = re.compile(r"^[a-z][a-z0-9_ -]* · ")
ENDRaw_RE = re.compile(r"\{%-?\s*endraw\s*-?%\}", re.IGNORECASE)
TAG_LINE_RE = re.compile(r"^\*\*标签\*\*[:：]")


@dataclass
class Item:
    date: str
    profile: str
    title: str
    url: str
    score: float
    summary: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", default=".", help="Checkout of the gh-pages branch")
    parser.add_argument("--config", default="data/config.github.json", help="Horizon config JSON")
    parser.add_argument("--days", type=int, default=7, help="Number of days to cover (default: 7)")
    parser.add_argument("--end", help="Last day to include (YYYY-MM-DD); default: yesterday in Asia/Shanghai")
    parser.add_argument("--no-llm", action="store_true", help="Skip the model call and emit the deterministic recap")
    return parser.parse_args()


def clean_body(lines: list[str]) -> str:
    """Strip source lines, tags and reference links, keeping the readable prose."""
    kept: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("<details"):
            break
        if not stripped or stripped == "---":
            continue
        if TAG_LINE_RE.match(stripped) or SOURCE_LINE_RE.match(stripped):
            continue
        kept.append(stripped)
    return " ".join(kept)


def parse_daily_post(path: Path) -> list[Item]:
    text = path.read_text(encoding="utf-8")
    text = FRONT_MATTER_RE.sub("", text, count=1)
    text = text.replace("{% raw %}", "").replace("{% endraw %}", "")

    items: list[Item] = []
    profile = "未分类"
    current: dict | None = None
    body_lines: list[str] = []

    def flush() -> None:
        nonlocal current, body_lines
        if current is not None:
            items.append(Item(summary=clean_body(body_lines), **current))
        current = None
        body_lines = []

    for line in text.splitlines():
        if line.startswith("## "):
            flush()
            profile = line[3:].strip()
            continue
        match = ITEM_HEADING_RE.match(line)
        if match:
            flush()
            current = {
                "date": path.name[:10],
                "profile": profile,
                "title": match.group("title").strip(),
                "url": match.group("url").strip(),
                "score": float(match.group("score")),
            }
            continue
        if current is not None:
            body_lines.append(line)
    flush()
    return items


def collect_items(posts_dir: Path, start: date, end: date) -> tuple[list[Item], list[str], list[str]]:
    """Return deduplicated items (oldest first), daily issue dates, and profile order."""
    by_url: dict[str, Item] = {}
    issue_dates: list[str] = []
    profile_order: list[str] = []
    for path in sorted(posts_dir.glob("*-summary-zh.md")):
        day_text = path.name[:10]
        try:
            day = date.fromisoformat(day_text)
        except ValueError:
            continue
        if not (start <= day <= end):
            continue
        parsed = parse_daily_post(path)
        if parsed:
            issue_dates.append(day_text)
        for item in parsed:
            if item.profile not in profile_order:
                profile_order.append(item.profile)
            key = item.url.rstrip("/")
            previous = by_url.get(key)
            if previous is None or item.score > previous.score:
                by_url[key] = item
    items = sorted(by_url.values(), key=lambda item: (item.date, item.profile, -item.score))
    return items, issue_dates, profile_order


def read_baseurl(site_dir: Path) -> str:
    config = site_dir / "_config.yml"
    if not config.exists():
        return ""
    match = BASEURL_RE.search(config.read_text(encoding="utf-8"))
    return match.group(1).strip().rstrip("/") if match else ""


def load_ai_config(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    ai = data.get("ai") or {}
    return {
        "provider": ai.get("provider", ""),
        "model": ai.get("model", ""),
        "base_url": (ai.get("base_url") or "").rstrip("/"),
        "api_key_env": ai.get("api_key_env", ""),
    }


def build_messages(items: list[Item], start: date, end: date) -> list[dict]:
    payload = [
        {
            "id": index,
            "date": item.date,
            "profile": item.profile,
            "title": item.title,
            "url": item.url,
            "score": item.score,
            "excerpt": item.summary[:700],
        }
        for index, item in enumerate(items, start=1)
    ]
    system = (
        "你是 Horizon 的中文资讯编辑。你会收到一周内多期「每日速递」收录的条目清单（JSON）。"
        "请把它们浓缩成一份「每周提要」，只输出一个 JSON 对象，不要输出 Markdown 代码块或任何额外解释。"
    )
    user = f"""时间范围：{start.isoformat()} 至 {end.isoformat()}，共 {len(items)} 条内容。

条目清单：
{json.dumps(payload, ensure_ascii=False)}

请输出符合以下结构的 JSON：
{{
  "overview": "150-220 字的本周综述：提炼 2-3 条贯穿本周的主线、变化或争议，说明对开发者或行业的影响；不要逐条罗列，不要编造未提供的事实。",
  "themes": [
    {{"title": "不超过 14 字的主题名", "summary": "80-160 字，综合相关条目并说明其意义；引用条目时使用 [条目标题](条目链接) 的形式，引用 1-3 条", "item_ids": [1, 4]}}
  ],
  "top_picks": [
    {{"id": 3, "reason": "不超过 40 字，说明为什么值得读"}}
  ]
}}

要求：
- themes 给 2-4 个，按重要性排序；top_picks 给 4-8 个，按推荐优先级排序。
- item_ids 与 top_picks 的 id 必须来自上面清单，不得虚构条目、链接或数字。
- 只使用清单中的事实，保留英文术语与专有名词；全部使用简体中文。
- 字符串内不要使用换行、不要使用 Markdown 标题。"""
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def call_model(ai_cfg: dict, messages: list[dict], timeout: int = 240) -> tuple[str, dict]:
    key_env = ai_cfg.get("api_key_env") or ""
    api_key = os.getenv(key_env, "").strip() if key_env else ""
    if not api_key:
        raise RuntimeError(f"missing API key in environment variable {key_env!r}")
    base_url = ai_cfg.get("base_url") or ""
    if not base_url or not ai_cfg.get("model"):
        raise RuntimeError("ai.base_url and ai.model must be configured")
    body = json.dumps(
        {
            "model": ai_cfg["model"],
            "messages": messages,
            "temperature": 0.3,
            "max_tokens": 4000,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    content = data["choices"][0]["message"]["content"]
    return content, data.get("usage") or {}


def parse_model_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        if start == -1:
            raise
        value, _ = json.JSONDecoder().raw_decode(text[start:])
    if not isinstance(value, dict):
        raise ValueError("model did not return a JSON object")
    return value


def clean_text(value: object) -> str:
    if not isinstance(value, str):
        return ""
    text = re.sub(r"\s+", " ", value).strip()
    text = re.sub(r"^#+\s*", "", text)
    return text.replace("{%", "{ %").replace("%}", "% }")


def normalize_plan(plan: dict, items: list[Item]) -> tuple[str, list[dict], list[tuple[Item, str]]]:
    overview = clean_text(plan.get("overview"))
    themes: list[dict] = []
    for theme in plan.get("themes") or []:
        if not isinstance(theme, dict):
            continue
        title = clean_text(theme.get("title"))[:40]
        summary = clean_text(theme.get("summary"))
        if title and summary:
            themes.append({"title": title, "summary": summary})
    themes = themes[:4]

    picks: list[tuple[Item, str]] = []
    seen: set[int] = set()
    for pick in plan.get("top_picks") or []:
        if not isinstance(pick, dict):
            continue
        try:
            item_id = int(pick.get("id"))
        except (TypeError, ValueError):
            continue
        if not (1 <= item_id <= len(items)) or item_id in seen:
            continue
        seen.add(item_id)
        picks.append((items[item_id - 1], clean_text(pick.get("reason"))[:80]))
    return overview, themes, picks[:8]


def generate_plan(
    items: list[Item], start: date, end: date, ai_cfg: dict, use_llm: bool, profile_order: list[str]
) -> tuple[str, list[dict], list[tuple[Item, str]], bool]:
    """Return (overview, themes, picks, ai_used)."""
    if use_llm:
        messages = build_messages(items, start, end)
        for attempt in range(1, 3):
            try:
                content, usage = call_model(ai_cfg, messages)
                plan = parse_model_json(content)
                overview, themes, picks = normalize_plan(plan, items)
                if overview and (themes or picks):
                    print(
                        f"Model ok (attempt {attempt}): prompt_tokens={usage.get('prompt_tokens')} "
                        f"completion_tokens={usage.get('completion_tokens')}",
                        file=sys.stderr,
                    )
                    return overview, themes, picks, True
                print(f"Model response incomplete (attempt {attempt}), retrying", file=sys.stderr)
            except (urllib.error.URLError, OSError, KeyError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
                print(f"Model call failed (attempt {attempt}): {exc}", file=sys.stderr)

    profiles = profile_counts(items, profile_order)
    breakdown = "、".join(f"{name} {count} 条" for name, count in profiles.items())
    overview = f"本周共收录 {len(items)} 条内容（{breakdown}）。以下为按板块整理的全部条目。"
    return overview, [], [], False


def profile_counts(items: list[Item], profile_order: list[str]) -> dict[str, int]:
    counts = {name: 0 for name in profile_order}
    for item in items:
        counts[item.profile] = counts.get(item.profile, 0) + 1
    return {name: count for name, count in counts.items() if count}


def escape_liquid(content: str) -> str:
    escaped = ENDRaw_RE.sub(
        lambda match: "{% endraw %}{{ '{%' }}" + match.group(0)[2:] + "{% raw %}",
        content,
    )
    return "{% raw %}\n" + escaped + "\n{% endraw %}\n"


def render_post(
    *,
    start: date,
    end: date,
    issue_date: date,
    items: list[Item],
    issue_dates: list[str],
    profile_order: list[str],
    overview: str,
    themes: list[dict],
    picks: list[tuple[Item, str]],
    ai_used: bool,
    baseurl: str,
) -> str:
    counts = profile_counts(items, profile_order)
    breakdown = "、".join(f"{name} {count} 条" for name, count in counts.items())
    lines: list[str] = [
        f"> 本期覆盖 {len(issue_dates)} 期日报、{len(items)} 条入选内容（{breakdown}）。",
        "",
    ]
    if overview:
        lines += ["## 本周概览", "", overview, ""]
    if themes:
        lines += ["## 本周主线", ""]
        for index, theme in enumerate(themes, start=1):
            lines += [f"### {index}. {theme['title']}", "", theme["summary"], ""]
    if picks:
        lines += ["## 本周必读", ""]
        for index, (item, reason) in enumerate(picks, start=1):
            suffix = f" — {reason}" if reason else ""
            lines.append(f"{index}. [{item.title}]({item.url}) ⭐️ {item.score:.1f}/10{suffix}")
        lines.append("")
    lines += ["## 分板块回顾", ""]
    grouped: dict[str, list[Item]] = {}
    for item in items:
        grouped.setdefault(item.profile, []).append(item)
    for profile in [name for name in profile_order if name in grouped] + [
        name for name in grouped if name not in profile_order
    ]:
        profile_items = grouped[profile]
        lines += [f"### {profile}（{len(profile_items)} 条）", ""]
        for item in sorted(profile_items, key=lambda entry: (-entry.score, entry.date)):
            lines.append(f"- [{item.title}]({item.url}) ⭐️ {item.score:.1f}/10 · {item.date[5:]}")
        lines.append("")
    lines += ["---", ""]
    if issue_dates:
        links = " · ".join(
            f"[{day[5:]}]({baseurl}/{day.replace('-', '/')}/summary-zh.html)" for day in issue_dates
        )
        lines += [f"本期日报：{links}。", ""]
    if ai_used:
        lines.append(
            f"*每周提要由 AI 基于 {start.isoformat()} 至 {end.isoformat()} 的每日速递归纳生成，条目事实与链接以各期日报为准。*"
        )
    else:
        lines.append(
            f"*本期为自动汇编（AI 归纳暂不可用），覆盖 {start.isoformat()} 至 {end.isoformat()} 的每日速递。*"
        )
    body = "\n".join(lines).rstrip() + "\n"
    title = f"Horizon Weekly: {start.isoformat()} ~ {end.isoformat()} (ZH)"
    front_matter = (
        "---\n"
        "layout: default\n"
        f'title: "{title}"\n'
        f"date: {issue_date.isoformat()}\n"
        "lang: zh\n"
        "weekly: true\n"
        "---\n\n"
    )
    return front_matter + escape_liquid(body)


def main() -> int:
    args = parse_args()
    site_dir = Path(args.site_dir).resolve()
    posts_dir = site_dir / "_posts"
    if not posts_dir.is_dir():
        print(f"error: {posts_dir} does not exist", file=sys.stderr)
        return 1

    today = datetime.now(TZ).date()
    end = date.fromisoformat(args.end) if args.end else today - timedelta(days=1)
    start = end - timedelta(days=args.days - 1)
    items, issue_dates, profile_order = collect_items(posts_dir, start, end)
    if not items:
        print(f"No daily digests with items between {start} and {end}; skipping weekly digest.")
        return 0

    ai_cfg = load_ai_config(Path(args.config))
    overview, themes, picks, ai_used = generate_plan(
        items, start, end, ai_cfg, use_llm=not args.no_llm, profile_order=profile_order
    )
    baseurl = read_baseurl(site_dir)
    content = render_post(
        start=start,
        end=end,
        issue_date=today,
        items=items,
        issue_dates=issue_dates,
        profile_order=profile_order,
        overview=overview,
        themes=themes,
        picks=picks,
        ai_used=ai_used,
        baseurl=baseurl,
    )
    output = posts_dir / f"{today.isoformat()}-weekly-zh.md"
    output.write_text(content, encoding="utf-8")
    print(f"Wrote {output} ({len(items)} items from {len(issue_dates)} issues, ai_used={ai_used})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
