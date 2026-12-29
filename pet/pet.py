"""根据 GitHub 最近的提交生成像素宠物 pet/pet.svg(只用标准库)。"""
import json, os, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

CN = timezone(timedelta(hours=8))
ART = {
    "蛋": ["....XXXX....", "...XooooX...", "..XooooooX..", "..XooXXooX..", ".XooooooooX.",
          ".XooooooooX.", ".XoXXooXXoX.", "..XooooooX..", "...XXXXXX..."],
    "幼崽": ["..XX....XX..", ".XooX..XooX.", ".XoooXXoooX.", "XooooooooooX", "XooEooooEooX",
           "XooooXXooooX", "XooooooooooX", ".XooooooooX.", "..XXXXXXXX.."],
    "成年": ["X....XX....X", "XX..XooX..XX", ".XXXooooXXX.", ".XooooooooX.", "XooEooooEooX",
           "XoooooXooooX", "XoooXXXXoooX", ".XooooooooX.", "..XX....XX.."],
}

def recent_commit_days(user, token):
    """返回最近 14 天里有推送的日期集合。"""
    days, since = set(), datetime.now(CN).date() - timedelta(days=13)
    for page in (1, 2, 3):
        req = urllib.request.Request(
            f"https://api.github.com/users/{user}/events/public?per_page=100&page={page}",
            headers={"User-Agent": "pixel-pet", **({"Authorization": f"Bearer {token}"} if token else {})})
        events = json.load(urllib.request.urlopen(req, timeout=20))
        for e in events:
            # 宠物自己的更新由机器人提交,不算数
            if e["type"] == "PushEvent" and e["actor"]["login"].lower() == user.lower():
                d = datetime.fromisoformat(e["created_at"].replace("Z", "+00:00")).astimezone(CN).date()
                if d >= since:
                    days.add(d)
        if len(events) < 100:
            break
    return days

def render(days, today):
    n = len(days)
    stage = "蛋" if n < 3 else "幼崽" if n < 8 else "成年"
    idle = (today - max(days)).days if days else 99
    mood, color = (("开心", "#ffb84d") if idle <= 1 else
                   ("有点饿", "#8fd3a8") if idle <= 3 else ("睡着了", "#9aa7c7"))
    px = []
    for y, row in enumerate(ART[stage]):
        for x, c in enumerate(row):
            if c == ".":
                continue
            fill = {"X": "#2b2438", "o": color}.get(c) or (color if mood == "睡着了" else "#2b2438")
            px.append(f'<rect x="{90+x*10}" y="{30+y*10}" width="10" height="10" fill="{fill}"/>')
            if c == "E" and mood == "睡着了":
                px.append(f'<rect x="{90+x*10}" y="{35+y*10}" width="10" height="3" fill="#2b2438"/>')
    zzz = '<text x="222" y="40" font-size="18">z Z</text>' if mood == "睡着了" else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="180" font-family="sans-serif" fill="#2b2438">
<rect width="300" height="180" rx="14" fill="#fff8ec"/>
<g>{"".join(px)}<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="1.6s" repeatCount="indefinite"/></g>
{zzz}<text x="150" y="148" text-anchor="middle" font-size="15">{stage} · {mood}</text>
<text x="150" y="168" text-anchor="middle" font-size="12">近 14 天有 {n} 天推送过代码</text>
</svg>
'''

if __name__ == "__main__":
    user = os.environ.get("PET_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER")
    if not user:
        raise SystemExit("请设置环境变量 PET_USER=你的GitHub用户名")
    days = recent_commit_days(user, os.environ.get("GITHUB_TOKEN"))
    Path(__file__).with_name("pet.svg").write_text(render(days, datetime.now(CN).date()), encoding="utf-8")
