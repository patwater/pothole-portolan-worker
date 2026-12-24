#!/usr/bin/env python3
"""Extract behavior for Seoul: derive claims from archived copies in sources/.

What is used (sources in Korean; methods given in English):
- The city's safety portal release of 15 August 2019 (news.seoul.go.kr/safe/archives/502636), from
  the road management division: the share of the city's road area with aged pavement and the aim to
  bring it to zero by 2028; the average pavement condition index (SPI, 포장상태지수) from a full survey
  of city-managed roads carried out from the previous year to May 2019, against the previous average;
  the fall in pothole occurrences over five years; potholes per millimetre of precipitation in 2015
  and 2018; and the 30-year pavement life-cycle plan of 2018 with its target pavement life.
- The city's safety portal release of 2 January 2026 (archives/517228): potholes from January to
  November 2025 against the five-year average for the same months, road damage complaints from
  January to September 2025 against the three-year average, high-rigidity concrete pavement at central
  bus stops, and the planned maintenance cycle.
- An Etoday news article of 1 January 2026 that reports the same release; used only to cross-check
  the 2025 figures, since it adds none of its own.
- The Seoul Open Data Plaza page for dataset OA-15385 (pothole repair statistics for city roads): the
  years its file covers. The file itself was not archived.
- The page for dataset OA-22398 (pothole repair locations, a service drawn from the city's pavement
  management system) gives no figure and is described in the dossier only.

What is not used:
- The 2019 release's 680 billion won (6800억원) of expected maintenance savings over 30 years is a won
  figure, which extract_common.run holds back (proposal 2026-12-13-001); it is written so the hold is
  logged.
- Precipitation figures are not pavement figures; they appear only in caveats.

Run with: python3 -I scripts/extract_seoul.py [--root DIR]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_common import NOT_STATED, ExtractError, Ledger, num, run  # noqa: E402

SLUG = "seoul"
R19 = "seoul-aged-pavement-502636"
R19_DOC = ("the Seoul Metropolitan Government safety portal release of 15 August 2019 from its road management division, "
           "과학적 도로포장 관리로 포트홀 43% 감소 (potholes down 43% through scientific pavement management)")
R26 = "seoul-safety-517228"
R26_DOC = ("the Seoul Metropolitan Government safety portal release of 2 January 2026 from its road management division, "
           "포트홀 27% 감소 (potholes down 27%), on the Seoul standard pavement model")
ET = "seoul-etoday-pothole-27pc"
D1 = "seoul-data-oa-15385"
POTHOLE_COUNT = ("The release does not say how potholes are counted; the city's open dataset on potholes (OA-15385) counts "
                 "pothole repairs (보수 개소수), so these are best read as potholes the city found and repaired. A count of "
                 "potholes is not an engineering survey of the pavement.")


def build(root):
    led = Ledger(root, SLUG)
    claims = []

    # ---- 2019 release -----------------------------------------------------------------------------
    a = led.arc(R19)
    if "서울특별시" not in a.flat:
        raise ExtractError("the 2019 release does not name Seoul")
    a.require(r"과학적 도로포장 관리로 포트홀 43% 감소", "2019 headline")
    a.require(r"안전총괄실 도로관리과", "road management division")
    if "2019-08-15" not in a.path.read_text(encoding="utf-8", errors="replace"):
        raise ExtractError("2019 publication date not found")
    aged, target = a.groups(r"서울 전체 도로면적 ([\d.]+)% 노후 포장…'(\d\d)년까지 제로화 노력", "aged share subtitle")
    aged2 = a.get(r"87년이 지난 현재 서울의 전체 도로면적의 ([\d.]+)%가 노후 됐습니다", "aged share in body")
    if aged != aged2:
        raise ExtractError("aged share differs between subtitle and body")
    aged = float(aged)
    claims.append(led.base(
        R19, id="sel-aged-pavement-share-2019",
        statement=f"Seoul reported in 2019 that {aged} percent of the city's total road area had aged pavement.",
        value=aged, unit="percent of road area", period="2019", kind="measured_condition",
        method=f"Read from {R19_DOC}; the subtitle and the body give the same figure (전체 도로면적의 30.4%가 노후).",
        confidence="provisional",
        caveats="The release does not define aged pavement (노후 포장), say whether it is judged by age or by condition, "
                "or give the survey behind it.",
        condition_index={"name": "share of total road area with aged pavement (노후 포장)", "scale": "percent of road area",
                         "survey_year": NOT_STATED, "network_share_surveyed": NOT_STATED, "survey_method": NOT_STATED}))
    claims.append(led.base(
        R19, id="sel-aged-pavement-zero-target",
        statement=f"In 2019 Seoul set the aim of bringing its aged pavement to zero by 20{target}.",
        value=f"20{target}", unit="(target year)", period="2019", kind="policy",
        method=f"Read from the subtitle of {R19_DOC} ('{target}년까지 제로화 노력, an effort to reach zero by '{target}).",
        confidence="provisional",
        caveats="Stated as an effort (노력), not a commitment with a plan or budget attached; no later progress figure "
                "is archived."))
    before, after = a.groups(r"서울시 관리도로 전수조사를 실시하여 포장상태지수\(SPI\)를 측정한 결과, 평균 ([\d.]+)에서 "
                             r"([\d.]+)로 향상됐으며", "SPI averages")
    a.require(r"시는 지난해부터 올 5월까지 서울시 관리도로 전수조사를 실시하여", "survey period and coverage")
    spi = {"name": "Seoul Pavement Index (포장상태지수, SPI)",
           "scale": "Not stated in this source; the release treats a higher average as an improvement.",
           "survey_year": "2018 to May 2019", "network_share_surveyed": 100,
           "survey_method": "A full survey (전수조사) of the roads the city manages; the survey technique is not stated."}
    claims.append(led.base(
        R19, id="sel-spi-average-2019",
        statement=f"A full survey of Seoul's city-managed roads, from 2018 to May 2019, found an average Seoul Pavement "
                  f"Index (SPI) of {after}.",
        value=float(after), unit="SPI (average)", period="2018-2019", kind="measured_condition",
        method=f"Read from {R19_DOC} (평균 6.3에서 6.64로 향상); the survey ran from the previous year (지난해) to May 2019.",
        confidence="provisional",
        caveats=f"The previous average was {before}; the release does not say when that was measured. The share surveyed "
                "is of city-managed roads (서울시 관리도로), not every road in Seoul. The index's range is not stated.",
        condition_index=spi))
    claims.append(led.base(
        R19, id="sel-spi-average-previous",
        statement=f"Before the 2018 to 2019 survey, the average Seoul Pavement Index (SPI) of the city's roads was {before}.",
        value=float(before), unit="SPI (average)", period="before 2018 (year not stated)", kind="measured_condition",
        method=f"Read from {R19_DOC} (평균 6.3에서 6.64로 향상, improved from an average of 6.3 to 6.64).",
        confidence="provisional",
        caveats="The release does not say when the earlier average was measured or on what share of the network.",
        condition_index={**spi, "survey_year": NOT_STATED, "network_share_surveyed": NOT_STATED,
                         "survey_method": NOT_STATED}))
    rain, drop = a.groups(r"5년간 강수량이 (\d+)% 증가했음에도 불구하고 포트홀 발생이 (\d+)% 감소한 것으로", "five-year change")
    claims.append(led.base(
        R19, id="sel-pothole-occurrence-fall-five-years-2019",
        statement=f"Seoul reported in 2019 that pothole occurrences had fallen by {drop} percent over five years.",
        value=int(drop), unit="percent fewer potholes", period="five years to 2019", kind="program_output",
        method=f"Read from {R19_DOC} (5년간 ... 포트홀 발생이 43% 감소).",
        confidence="provisional",
        caveats=f"The release says this came although precipitation rose {rain} percent over the same five years; it does "
                "not give the counts or the exact years. " + POTHOLE_COUNT))
    p15, p18 = a.groups(r"강수량 1mm당 포트홀 발생은 '15년도 ([\d.]+)건에서 '18년도 ([\d.]+)건으로 줄었습니다", "per mm figures")
    for year, v in (("2015", p15), ("2018", p18)):
        claims.append(led.base(
            R19, id=f"sel-potholes-per-mm-precipitation-{year}",
            statement=f"Seoul recorded {v} potholes per millimetre of precipitation in {year}.",
            value=float(v), unit="potholes per mm of precipitation", period=year, kind="program_output",
            method=f"Read from {R19_DOC} (강수량 1mm당 포트홀 발생, '15년도 46.6건에서 '18년도 24.8건).",
            confidence="provisional",
            caveats="A ratio the city computed; the pothole counts and precipitation totals behind it are not given. "
                    + POTHOLE_COUNT))
    life_from, life_to = a.groups(r"포장 수명도 기존 ([\d.]+)년에서 (\d+)년으로 연장시키고", "pavement life")
    a.require(r"시는 30년 생애주기 도로포장 유지관리 기본계획을 '18년 수립하여 추진 중입니다", "life-cycle plan")
    claims.append(led.base(
        R19, id="sel-pavement-life-target-years-2018-plan",
        statement=f"Seoul's 30-year pavement life-cycle maintenance plan, set in 2018, aims to extend pavement life to "
                  f"{life_to} years.",
        value=int(life_to), unit="years of pavement life", period="2018", kind="policy",
        method=f"Read from {R19_DOC} (포장 수명도 기존 6.3년에서 10년으로 연장).",
        confidence="provisional",
        caveats=f"The release puts the existing pavement life at {life_from} years. A plan target, not a result."))
    savings = num(a.get(r"향후 30년간 도로포장 유지관리비용 (\d+)억원도 절감할 수 있을 것으로", "savings"))
    claims.append(led.base(
        R19, id="sel-pavement-maintenance-savings-30-years",
        statement=f"Seoul expected its 2018 pavement plan to save {savings * 100} million won in maintenance over 30 years.",
        value=savings * 100, unit="million South Korean won", period="2018-2048", kind="spending",
        method=f"Read from {R19_DOC} (6800억원, where 억 is 100 million), converted to millions.",
        confidence="provisional", caveats="An expected saving, not money spent."))

    # ---- 2026 release -------------------------------------------------------------------------------
    b = led.arc(R26)
    if "서울특별시" not in b.flat:
        raise ExtractError("the 2026 release does not name Seoul")
    b.require(r"재난안전실 도로관리과", "road management division")
    if "2026-01-02" not in b.path.read_text(encoding="utf-8", errors="replace"):
        raise ExtractError("2026 publication date not found")
    n25, avg5, pct = b.groups(r"25년 1~11월 서울 시내 포트홀 발생 건수는 ([\d,]+)건으로, 최근 5년 동기간 평균인 ([\d,]+)건 대비 "
                              r"([\d.]+)% 감소한 것으로", "2025 pothole sentence")
    rain25, rain5 = b.groups(r"같은 기간 누적 강수량은 ([\d,]+)㎜로 최근 5년 평균 ([\d,]+)㎜을 웃돌았음에도", "2025 rainfall")
    n25, avg5, pct = num(n25), num(avg5), float(pct)
    if round(100 * (avg5 - n25) / avg5, 1) != pct:
        raise ExtractError("the stated percentage does not follow from the two counts")
    e = led.arc(ET)
    e.require(r"1일 서울시는 지난해 1~11월 포트홀 발생 건수가 1만8948건으로, 최근 5년 동기간 평균\(2만5816건\)보다 26\.6% 줄었다고",
              "Etoday repeats the 2025 counts")
    rain_note = (f"Precipitation over the same months was {rain25} mm against a five-year average of {rain5} mm. ")
    claims.append(led.base(
        R26, id="sel-potholes-jan-nov-2025",
        statement=f"Seoul recorded {n25:,} potholes on its roads from January to November 2025.",
        value=n25, unit="potholes", period="January-November 2025", kind="program_output",
        method=f"Read from {R26_DOC}; an Etoday article of 1 January 2026 reports the same figures.",
        confidence="provisional", caveats=rain_note + POTHOLE_COUNT))
    claims.append(led.base(
        R26, id="sel-potholes-jan-nov-five-year-average",
        statement=f"Over the five years before 2025, Seoul recorded an average of {avg5:,} potholes from January to November.",
        value=avg5, unit="potholes (five-year average)", period="January-November, five years before 2025",
        kind="program_output",
        method=f"Read from {R26_DOC} (최근 5년 동기간 평균, the average of the same period over the last five years).",
        confidence="provisional",
        caveats="The release does not name the five years. " + POTHOLE_COUNT))
    claims.append(led.base(
        R26, id="sel-potholes-fall-2025",
        statement=f"Seoul's potholes from January to November 2025 were {pct} percent fewer than the five-year average for "
                  "those months.",
        value=pct, unit="percent fewer potholes", period="January-November 2025", kind="program_output",
        method=f"Read from {R26_DOC}; the two counts it gives reproduce the percentage.",
        confidence="provisional",
        caveats="The city attributes the fall to its Seoul standard pavement model (서울형 도로포장 표준모델); the release "
                "gives no test of that cause. " + rain_note + POTHOLE_COUNT))
    c25, c3 = b.groups(r"25년 1~9월 기준 도로 파손 등과 관련된 민원은 ([\d,]+)건으로, 최근 3년간 같은 기간 평균 ([\d,]+)건 대비 약 8% "
                       r"감소했다", "complaints sentence")
    c25, c3 = num(c25), num(c3)
    complaint = ("Complaints about road damage and similar problems (도로 파손 등과 관련된 민원); the release does not say "
                 "which channels or categories are counted. A count of complaints measures how much residents report, "
                 "not the state of the roads.")
    claims.append(led.base(
        R26, id="sel-road-damage-complaints-jan-sep-2025",
        statement=f"Seoul received {c25:,} complaints (resident requests) about road damage from January to September 2025.",
        value=c25, unit="complaints", period="January-September 2025", kind="reported_demand",
        method=f"Read from {R26_DOC}.",
        confidence="provisional",
        caveats=complaint + f" The release puts the three-year average for the same months at {c3:,}, about 8 percent more."))
    claims.append(led.base(
        R26, id="sel-road-damage-complaints-jan-sep-three-year-average",
        statement=f"Over the three years before 2025, Seoul received an average of {c3:,} complaints (resident requests) "
                  "about road damage from January to September.",
        value=c3, unit="complaints (three-year average)", period="January-September, three years before 2025",
        kind="reported_demand",
        method=f"Read from {R26_DOC} (최근 3년간 같은 기간 평균).",
        confidence="provisional", caveats=complaint + " The release does not name the three years."))
    stops, done, year_end = b.groups(r"고강성 콘크리트 포장은 현재 중앙버스전용차로 버스정류장 (\d+)곳 중 (\d+)곳에 설치돼 있으며, 시는 "
                                     r"(\d{4})년까지 단계적으로 교체를 완료할 계획이다", "bus stop sentence")
    stops, done = int(stops), int(done)
    claims.append(led.base(
        R26, id="sel-bus-stops-high-rigidity-concrete-2025",
        statement=f"High-rigidity concrete pavement had been laid at {done} of Seoul's {stops} central bus-lane stops by the "
                  "end of 2025.",
        value=done, unit="central bus-lane stops", period="2025", kind="program_output",
        method=f"Read from {R26_DOC} (버스정류장 403곳 중 136곳에 설치).",
        confidence="provisional",
        caveats=f"The city plans to finish replacing the rest by {year_end}. The release says the concrete pavement was "
                "first used at central bus stops in 2010."))
    cyc_from, cyc_to = b.groups(r"유지관리 주기를 기존 (\d+)년에서 (\d+)년으로 연장할 계획이다", "maintenance cycle")
    claims.append(led.base(
        R26, id="sel-maintenance-cycle-target-years-2026",
        statement=f"Seoul plans to lengthen the maintenance cycle of its general traffic lanes to {cyc_to} years, as stated "
                  "in 2026.",
        value=int(cyc_to), unit="years between maintenance", period="2026", kind="policy",
        method=f"Read from {R26_DOC} (유지관리 주기를 기존 8년에서 10년으로 연장할 계획).",
        confidence="provisional",
        caveats=f"The current cycle is given as {cyc_from} years. A plan, using heat- and moisture-resistant pavement "
                "materials, not a result."))

    # ---- Open Data Plaza OA-15385 -------------------------------------------------------------------
    d = led.arc(D1)
    d.require(r"서울시 시도 포트홀 보수현황 서울특별시 시도 포트홀 보수정보입니다\.", "dataset title")
    d.require(r"제공기관 서울특별시 제공부서 재난안전실 도로기획관 도로관리과", "publisher")
    y0, y1 = (int(x) for x in d.groups(r"(\d{4})_(\d{4})년 시도 포트홀보수 개소수통계_\d+\.xlsx", "file name years"))
    claims.append(led.base(
        D1, id="sel-open-data-pothole-repair-years",
        statement=f"Seoul's open data file of pothole repair statistics for city roads covers {y1 - y0 + 1} years, {y0} to {y1}.",
        value=y1 - y0 + 1, unit="years of pothole repair statistics", period=f"{y0}-{y1}", kind="policy",
        method="Read from the file name listed on the Seoul Open Data Plaza page for dataset OA-15385 "
               "(2016_2025년 시도 포트홀보수 개소수통계), counting the years inclusively.",
        confidence="provisional",
        caveats="The page's description says the file gives two years of statistics (2개년도), which the file name "
                "contradicts; the file itself was not archived, so no counts are taken from it. It counts repair "
                "locations (보수 개소수) on city roads (시도)."))
    return claims


if __name__ == "__main__":
    sys.exit(run(SLUG, build, doc=__doc__))
