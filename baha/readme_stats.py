"""Update only the bounded README statistics section in a private main workflow."""
import json
import os
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from .state import VERIFIED

START = "<!-- PERSONAL_SIGNIN_STATS_START -->"
END = "<!-- PERSONAL_SIGNIN_STATS_END -->"
LEGACY = "<div align=\"center\">\n\n[![開發者實際簽到統計（已驗證日數、最後驗證時間）](docs/assets/signin-stats.svg)](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.2/#signin-stats-title)\n\n</div>"
TAIPEI = timezone(timedelta(hours=8))


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate ledger key")
        result[key] = value
    return result


def summary(path, now):
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique)
    if type(data.get("blocked")) is not bool or not isinstance(data.get("days"), dict):
        raise ValueError("Invalid ledger")
    today = now.astimezone(TAIPEI).date()
    verified = {}
    for key, row in data["days"].items():
        day = date.fromisoformat(key)
        if day.isoformat() != key or day > today or not isinstance(row, dict) or not isinstance(row.get("status"), str):
            raise ValueError("Invalid ledger entry")
        if row["status"] not in VERIFIED:
            continue
        stamp = datetime.fromisoformat(row["time"])
        if stamp.tzinfo is None or stamp.astimezone(TAIPEI).date() != day or stamp > now:
            raise ValueError("Invalid verified time")
        verified[day] = (row["status"], stamp.astimezone(TAIPEI))
    if not verified:
        return None
    last = max(verified)
    streak = 0
    day = last
    while day in verified:
        streak += 1
        day -= timedelta(days=1)
    return (sum(status == "signed" for status, _ in verified.values()), len(verified), streak, verified[last][1])


def render(path, now):
    title = "### 我的實際簽到統計\n\n"
    note = "\n\n每日去重，僅統計本私人庫已記錄並驗證的日期；不包含未驗證、重複執行或測試。"
    try:
        stats = summary(path, now)
    except FileNotFoundError:
        return title + "尚未建立簽到紀錄，待首次驗證。" + note
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError):
        return title + "目前無法核對簽到紀錄，統計暫不顯示。" + note
    if stats is None:
        return title + "尚無已驗證的簽到紀錄。" + note
    signed, verified, streak, last = stats
    age = now - last
    label = "（資料已超過 48 小時，待同步）" if age > timedelta(hours=48) else ("（今日尚未驗證）" if last.date() != now.astimezone(TAIPEI).date() else "（今日已驗證）")
    return title + (
        "| 自動簽到成功 | 已驗證簽到 | 連續驗證天數 |\n"
        "| :---: | :---: | :---: |\n"
        f"| **{signed} 天** | **{verified} 天** | **{streak} 天** |\n\n"
        f"最後驗證：{last.strftime('%Y/%m/%d %H:%M')}（台灣時間）{label}\n\n"
        "自動成功只計 signed；已驗證另含原本已簽的 already_signed；連續天數截至最後驗證日。"
    ) + note


def update_readme(readme, ledger, now):
    original = readme.read_bytes().decode("utf-8")
    block = f"{START}\n{render(ledger, now)}\n{END}"
    if original.count(START) == original.count(END) == 1 and original.index(START) < original.index(END):
        first = original.index(START)
        last = original.index(END) + len(END)
        updated = original[:first] + block + original[last:]
    elif START not in original and END not in original and original.count(LEGACY) == 1:
        updated = original.replace(LEGACY, block, 1)
    else:
        # Do not rewrite unexpected or ambiguous user-authored content.
        raise ValueError("README statistics markers missing or ambiguous")
    if updated != original:
        temp = readme.with_suffix(".stats.tmp")
        temp.write_bytes(updated.encode("utf-8"))
        temp.replace(readme)
        return True
    return False


def main():
    if os.environ.get("README_STATS_PRIVATE") != "true" or os.environ.get("GITHUB_REF") != "refs/heads/main" or os.environ.get("GITHUB_REPOSITORY", "").lower() == "enas31-tech/bahamut-auto-sign-v2.2":
        print("Personal statistics update skipped: private main only.")
        return 0
    try:
        changed = update_readme(Path("README.md"), Path("signin-state.json"), datetime.now(TAIPEI))
    except (OSError, ValueError):
        print("Personal statistics update stopped: README unavailable or markers invalid.")
        return 1
    print("Personal statistics updated." if changed else "Personal statistics unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
