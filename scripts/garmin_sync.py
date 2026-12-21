"""Reads weigh-ins from Garmin Connect and writes garmin-weights.json (one value per day).
Weights deleted in the Garmin app disappear from the file on the next run."""
import datetime as dt
import json
import os
import sys

OUT = "garmin-weights.json"
DAYS = int(os.environ.get("DAYS", "120"))


def to_kg(v):
    v = float(v)
    return v / 1000.0 if v > 1000 else v  # Garmin reports grams


def day_of(m, summary_date):
    d = m.get("calendarDate") or summary_date
    if d:
        return str(d)[:10]
    ts = m.get("date") or m.get("timestampGMT")
    if ts:
        return dt.datetime.utcfromtimestamp(float(ts) / 1000.0).strftime("%Y-%m-%d")
    return None


def parse(data):
    """Returns {day: (timestamp, kg, bodyfat)}; the last weigh-in of a day wins."""
    per_day = {}
    entries = []
    for day in data.get("dailyWeightSummaries") or []:
        for m in day.get("allWeightMetrics") or []:
            entries.append((m, day.get("summaryDate")))
    if not entries:
        for m in data.get("dateWeightList") or []:
            entries.append((m, None))
    for m, sd in entries:
        w = m.get("weight")
        if not w:
            continue
        d = day_of(m, sd)
        if not d:
            continue
        ts = float(m.get("timestampGMT") or m.get("date") or 0)
        if d not in per_day or ts >= per_day[d][0]:
            fat = m.get("bodyFat")
            per_day[d] = (ts, round(to_kg(w), 1), round(float(fat), 1) if fat else None)
    return per_day


def main():
    from garminconnect import Garmin

    api = Garmin(os.environ["GARMIN_EMAIL"], os.environ["GARMIN_PASSWORD"])
    api.login()
    end = dt.date.today()
    start = end - dt.timedelta(days=DAYS)
    data = api.get_weigh_ins(start.isoformat(), end.isoformat())
    if not isinstance(data, dict) or ("dailyWeightSummaries" not in data and "dateWeightList" not in data):
        print("Unexpected answer from Garmin, nothing written.")
        sys.exit(1)
    fresh = parse(data)

    old = {"weights": []}
    if os.path.exists(OUT):
        try:
            old = json.load(open(OUT))
        except Exception:
            pass
    keep = [w for w in old.get("weights", []) if w["d"] < start.isoformat()]
    new = keep + [
        {"d": d, "kg": v[1], **({"fat": v[2]} if v[2] else {})} for d, v in sorted(fresh.items())
    ]
    if new == old.get("weights") and old.get("from") == start.isoformat():
        print("No changes.")
        return
    out = {
        "updated": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "from": start.isoformat(),
        "weights": new,
    }
    json.dump(out, open(OUT, "w"), indent=1)
    print("Written %d weights (%d in the last %d days)." % (len(new), len(fresh), DAYS))


if __name__ == "__main__":
    main()
