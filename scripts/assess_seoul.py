#!/usr/bin/env python3
"""Assess behavior for Seoul: re-derive every claim from its archive by a second path.

Extract read regex-stripped HTML as one flattened string. This script reads the html.parser text
nodes. Where the release states a figure twice, it takes the other statement: the 2026 pothole and
maintenance-cycle figures come from the release's bullet summary rather than its body, and the 2019
aged-pavement share from the subtitle rather than the body. Each derivation checks the page still
names Seoul (서울특별시).

Usage: python3 -I scripts/assess_seoul.py [--root DIR] [--dry-run]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assess_common import main  # noqa: E402

SLUG = "seoul"
R19 = "seoul-aged-pavement-502636"
R26 = "seoul-safety-517228"
D1 = "seoul-data-oa-15385"
COUNT = "the release does not say how potholes are counted"
JUDGMENT = {
    "sel-aged-pavement-share-2019": "aged pavement (노후 포장) is not defined and no survey is named",
    "sel-aged-pavement-zero-target": "stated as an effort, with no plan attached",
    "sel-spi-average-2019": "the index's range is not stated",
    "sel-spi-average-previous": "the year of the earlier average is not stated",
    "sel-pothole-occurrence-fall-five-years-2019": COUNT + ", and the five years are not named",
    "sel-potholes-per-mm-precipitation-2015": COUNT + "; a ratio whose inputs are not given",
    "sel-potholes-per-mm-precipitation-2018": COUNT + "; a ratio whose inputs are not given",
    "sel-potholes-jan-nov-five-year-average": COUNT + ", and the five years are not named",
    "sel-road-damage-complaints-jan-sep-2025": "the release does not say which complaint channels or categories are counted",
    "sel-road-damage-complaints-jan-sep-three-year-average": "the three years and the channels counted are not named",
    "sel-open-data-pothole-repair-years": "the page's description (two years) contradicts the file name",
}
Q = "['‘’]"


def body(t, sid, starts):
    return next(ln for ln in t.lines(sid) if ln.startswith(starts))


def derive(t, cid):
    sid = D1 if cid == "sel-open-data-pothole-repair-years" else (R26 if cid in R26_IDS else R19)
    if not any("서울특별시" in ln for ln in t.lines(sid)):
        return None, "page no longer names Seoul"
    if cid == "sel-aged-pavement-share-2019":
        m = re.fullmatch(rf"서울 전체 도로면적 ([\d.]+)% 노후 포장…{Q}(\d\d)년까지 제로화 노력", body(t, R19, "서울 전체 도로면적"))
        return float(m.group(1)), "subtitle node: 서울 전체 도로면적 N% 노후 포장"
    if cid == "sel-aged-pavement-zero-target":
        m = re.fullmatch(rf"서울 전체 도로면적 [\d.]+% 노후 포장…{Q}(\d\d)년까지 제로화 노력", body(t, R19, "서울 전체 도로면적"))
        return f"20{m.group(1)}", "subtitle node: 'YY년까지 제로화"
    if cid in ("sel-spi-average-2019", "sel-spi-average-previous", "sel-pothole-occurrence-fall-five-years-2019"):
        ln = body(t, R19, "시는 지난해부터 올 5월까지 서울시 관리도로 전수조사를")
        m = re.search(r"포장상태지수\(SPI\)를 측정한 결과, 평균 ([\d.]+)에서 ([\d.]+)로 향상됐으며.*포트홀 발생이 (\d+)% 감소", ln)
        got = {"sel-spi-average-previous": float(m.group(1)), "sel-spi-average-2019": float(m.group(2)),
               "sel-pothole-occurrence-fall-five-years-2019": int(m.group(3))}[cid]
        return got, "body node on the full survey of city-managed roads"
    if cid.startswith("sel-potholes-per-mm-precipitation-"):
        m = re.search(rf"강수량 1mm당 포트홀 발생은 {Q}15년도 ([\d.]+)건에서 {Q}18년도 ([\d.]+)건으로", body(t, R19, "포트홀은 강우량과"))
        return float(m.group(1) if cid.endswith("2015") else m.group(2)), "body node: 강수량 1mm당 포트홀 발생"
    if cid == "sel-pavement-life-target-years-2018-plan":
        ln = body(t, R19, "시는 30년 생애주기 도로포장 유지관리 기본계획을")
        if not re.search(rf"{Q}18년 수립", ln):
            return None, "plan year changed"
        return int(re.search(r"포장 수명도 기존 [\d.]+년에서 (\d+)년으로", ln).group(1)), "body node on the life-cycle plan"
    if cid.startswith("sel-potholes-"):
        m = re.fullmatch(r"- 25년 1~11월 포트홀 ([\d,]+)건, 최근 5년 동기 평균 ([\d,]+)건 대비 ([\d.]+)% 감소", body(t, R26, "- 25년 1~11월"))
        n, avg, pct = int(m.group(1).replace(",", "")), int(m.group(2).replace(",", "")), float(m.group(3))
        got = {"sel-potholes-jan-nov-2025": n, "sel-potholes-jan-nov-five-year-average": avg, "sel-potholes-fall-2025": pct}[cid]
        return got, "bullet summary node: - 25년 1~11월 포트홀 N건, 최근 5년 동기 평균 M건 대비 P% 감소"
    if cid.startswith("sel-road-damage-complaints-"):
        m = re.search(r"25년 1~9월 기준 도로 파손 등과 관련된 민원은 ([\d,]+)건으로, 최근 3년간 같은 기간 평균 ([\d,]+)건",
                      body(t, R26, "□ 실질적인 시민 불편도"))
        return int(m.group(1 if cid.endswith("2025") else 2).replace(",", "")), "body node on complaints"
    if cid == "sel-bus-stops-high-rigidity-concrete-2025":
        m = re.search(r"버스정류장 (\d+)곳 중 (\d+)곳에 설치", body(t, R26, "○ 고강성 콘크리트 포장은 현재"))
        return int(m.group(2)), "body node: 버스정류장 T곳 중 N곳에 설치"
    if cid == "sel-maintenance-cycle-target-years-2026":
        m = re.fullmatch(r"- 도로 수명 늘리고 유지관리 주기 (\d+)→(\d+)년 연장, .*", body(t, R26, "- 도로 수명 늘리고"))
        return int(m.group(2)), "bullet summary node: 유지관리 주기 8→10년 연장"
    if cid == "sel-open-data-pothole-repair-years":
        names = {ln for ln in t.lines(D1) if ln.endswith("개소수통계_260819.xlsx")}
        if len(names) != 1:
            return None, "file name not found once"
        y0, y1 = (int(x) for x in re.match(r"(\d{4})_(\d{4})년", names.pop()).groups())
        return y1 - y0 + 1, "html.parser node with the file name, years counted inclusively"
    return "PENDING", "no derivation written"


R26_IDS = {"sel-potholes-jan-nov-2025", "sel-potholes-jan-nov-five-year-average", "sel-potholes-fall-2025",
           "sel-road-damage-complaints-jan-sep-2025", "sel-road-damage-complaints-jan-sep-three-year-average",
           "sel-bus-stops-high-rigidity-concrete-2025", "sel-maintenance-cycle-target-years-2026"}


if __name__ == "__main__":
    sys.exit(main(SLUG, derive, JUDGMENT, doc=__doc__))
