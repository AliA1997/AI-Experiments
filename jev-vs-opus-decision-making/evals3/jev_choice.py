"""Round 3b: Jev through its native Choice question (all options judged together).

Usage: python jev_choice.py <run> [limit]
Reads only questions/partNN.json (no keys). The API key comes from the
environment (TYPE_SAFE_AI_KEY) and is never written or printed.
Writes answers/jevchoice_r<run>.json and jev_work/choice_r<run>_usage.json.
"""
import glob, json, os, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://api.typesafe.ai/v1/systemone"
MODEL = os.environ.get("JEV_MODEL", "jev-latest")
KEY = next((os.environ[k].strip() for k in ("TYPE_SAFE_AI_KEY", "TYPESAFE_API_KEY", "TYPESAFE_AI_API_KEY")
            if os.environ.get(k, "").strip()), None)


def ask(q):
    body = json.dumps({
        "model": MODEL,
        "state": {"context": q["context"], "question": q["question"]},
        "questions": {"answer": {
            "type": "choice",
            "instructions": "Read `context`, then pick the single best option to answer `question`.",
            "criteria": q["options"]}},
    }).encode("utf-8")
    for attempt in range(6):
        req = urllib.request.Request(URL, data=body, method="POST", headers={
            "Authorization": "Bearer " + KEY, "Content-Type": "application/json", "User-Agent": "eval-client/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.load(r)
            a = d["answers"]["answer"]
            p = a["probabilities"]
            return q["qid"], {"answer": a["choice"], "conf": p[a["choice"]], "confidence_field": a.get("confidence"),
                              "probs": p}, d["usage"], d.get("model")
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:300]
            if e.code != 429 and e.code < 500:
                raise RuntimeError("%s HTTP %d: %s" % (q["qid"], e.code, msg))
            time.sleep(2 ** attempt * 0.5)
        except urllib.error.URLError:
            time.sleep(2 ** attempt * 0.5)
    raise RuntimeError("%s: gave up after retries" % q["qid"])


def main():
    if not KEY:
        sys.exit("No API key: set TYPE_SAFE_AI_KEY in the environment")
    run = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    qs = []
    for p in sorted(glob.glob(os.path.join(HERE, "questions", "part*.json"))):
        with open(p, encoding="utf-8") as f:
            qs += json.load(f)
    qs = qs[:limit]
    t = time.time()
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(ask, qs))
    secs = time.time() - t
    tin = sum(r[2]["input_tokens"] for r in res)
    usage = {"questions": len(res), "input_tokens": tin, "output_tokens": sum(r[2].get("output_tokens", 0) for r in res),
             "usd_at_0.042_per_M_input": tin * 0.042 / 1e6, "seconds": round(secs, 1), "models": sorted({str(r[3]) for r in res})}
    print(json.dumps(usage))
    if limit:
        print(json.dumps([(r[0], r[1]) for r in res[:3]], indent=1))
        return
    for name, obj in (("answers/jevchoice_r%s.json" % run, {r[0]: r[1] for r in res}),
                      ("jev_work/choice_r%s_usage.json" % run, usage)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=1)


if __name__ == "__main__":
    main()
