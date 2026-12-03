#!/usr/bin/env python3
"""pangram_check: בדיקת טקסט ב-Pangram עם פירוט לפי קטעים.
מפתח: משתנה סביבה PANGRAM_API_KEY או הקובץ ~/.pangram_key. הטקסט מקובץ או מ-stdin.
שימוש: python3 pangram_check.py [--free | --record N | --yes [--flagged-out קבצ.json]] [--first 100] [--model pangram-4] קובץ.txt
--first N בודק רק N מילים ראשונות (100 מילים = 0.05$)
בלי --yes הסקריפט מציג רק הערכת עלות ולא קורא ל-API (כל בדיקה עולה כסף)."""
import sys, os, json, time, urllib.request

BASE = "https://text.external-api.pangram.com"
PRICE_PER_100_WORDS = 0.05  # לפי docs.pangram.com ו-pangram.com/pricing, נבדק 3.12.2026

def key():
    k = os.environ.get("PANGRAM_API_KEY")
    if k: return k.strip()
    p = os.path.expanduser("~/.pangram_key")
    if os.path.exists(p): return open(p).read().strip()
    sys.exit("אין מפתח: הגדר PANGRAM_API_KEY או כתוב אותו לקובץ ~/.pangram_key (הרשאות 600)")

def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
        headers={"Content-Type": "application/json", "x-api-key": key()})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def estimate(text):
    words = len(text.split())
    units = max(1, -(-words // 100))
    return words, units * PRICE_PER_100_WORDS

def flagged(res, threshold=0.5):
    """הקטעים שמעל הסף, בסדר המקורי. אלה היחידים שמעבירים לשכתוב."""
    ws = [w for w in (res.get("windows") or []) if w.get("ai_assistance_score", 0) >= threshold]
    return sorted(ws, key=lambda w: w.get("start_index", 0))

def report(res, top=5):
    """הדפסה קריאה של תשובת Pangram. מופרד כדי שאפשר לבדוק בלי קריאה בתשלום."""
    pred = res.get("prediction_short", "?")
    print(f"סיווג: {pred} | גרסה {res.get('version')}")
    print(f"AI {res.get('fraction_ai',0):.0%} | בסיוע AI {res.get('fraction_ai_assisted',0):.0%} | אנושי {res.get('fraction_human',0):.0%}")
    ws = res.get("windows") or []
    ws = sorted(ws, key=lambda w: w.get("ai_assistance_score", 0), reverse=True)[:top]
    if len(res.get("windows") or []) == 1:
        print("\nהטקסט חזר כקטע אחד, ולכן אי אפשר לדעת איפה בדיוק. בדוק קטעים קצרים בנפרד (פסקה בכל פעם).")
    if ws: print(f"\n{len(ws)} הקטעים הכי חשודים (לשכתב קודם אותם):")
    for w in ws:
        t = " ".join(w.get("text", "").split())
        print(f"- {w.get('label')} | ציון {w.get('ai_assistance_score',0):.2f} | ביטחון {w.get('confidence')} | {w.get('word_count')} מילים")
        print(f"  {t[:160]}")
        if w.get("is_humanized"): print(f"  סימן: זוהה שימוש בכלי הומניזר ({w.get('humanizer_score',0):.2f})")
    fl = flagged(res)
    if fl:
        print(f"\n{len(fl)} קטעים מעל הסף 0.5. רק אותם מעבירים לשכתוב (humanizer), לא את כל הטקסט:")
    if pred == "AI" or res.get("fraction_ai", 0) > 0.5:
        print("\nציון גבוה אינו פסק דין על הצלחה. לפרסום ציבורי שכתב מחדש את הקטעים למעלה. להודעה פרטית אל תשכתב לפי הציון.")

FREE_CREDITS_PER_DAY = 20   # לפי pangram.com/knowledge-hub/what-is-an-ai-detection-credit (נבדק 3.12.2026): 20 קרדיטים ליום, קרדיט = 100 מילים
USAGE_FILE = os.path.expanduser("~/.pangram_free_usage.json")

def free_mode(text, record=None):
    """שכבה חינמית: אין קריאה ל-API. מחשב כמה קרדיטים נשארו היום, חותך את הטקסט לתקציב,
    ומדפיס חלקים להדבקה ב-pangram.com. --record N מעדכן כמה קרדיטים נוצלו בפועל."""
    import datetime
    today = datetime.date.today().isoformat()
    try: use = json.load(open(USAGE_FILE))
    except Exception: use = {}
    used = use.get(today, 0)
    if record is not None:
        use = {today: used + record}  # שומר רק את היום הנוכחי
        json.dump(use, open(USAGE_FILE, "w")); used += record
        print(f"נרשם. נוצלו היום {used} מתוך {FREE_CREDITS_PER_DAY} קרדיטים."); return
    left = FREE_CREDITS_PER_DAY - used
    words = text.split()
    need = max(1, -(-len(words) // 100))
    print(f"נוצלו היום {used}/{FREE_CREDITS_PER_DAY} קרדיטים, נשארו {left} (כ-{left*100} מילים).")
    print(f"הטקסט: {len(words)} מילים = {need} קרדיטים.")
    if left <= 0:
        print("אין קרדיטים חינמיים להיום. אפשר לחכות למחר או לבדוק 100 מילים ב-API (0.05$)."); return
    take = min(need, left)
    chunk = " ".join(words[:take * 100])
    print(f"\nהדבק ב-pangram.com (Try it free) את {take * 100 if take < need else len(words)} המילים הבאות, ואז הרץ --record {take}:\n")
    print(chunk)
    if take < need: print(f"\n(נחתך: נשארו {len(words) - take*100} מילים לבדיקה מחר)")

def main():
    a = sys.argv[1:]
    yes = "--yes" in a; a = [x for x in a if x != "--yes"]
    model = "pangram-4"
    if "--model" in a:
        i = a.index("--model"); model = a[i+1]; del a[i:i+2]
    free = "--free" in a; a = [x for x in a if x != "--free"]
    record = None
    if "--record" in a:
        i = a.index("--record"); record = int(a[i+1]); del a[i:i+2]
        free_mode("", record); return
    out_file = None
    if "--flagged-out" in a:
        i = a.index("--flagged-out"); out_file = a[i+1]; del a[i:i+2]
    first = None
    if "--first" in a:
        i = a.index("--first"); first = int(a[i+1]); del a[i:i+2]
    text = open(a[0], encoding="utf-8").read() if a else sys.stdin.read()
    text = text.strip()
    if first:
        text = " ".join(text.split()[:first])  # בדיקה זולה: רק N המילים הראשונות
    if not text: sys.exit("אין טקסט")
    if free:
        return free_mode(text)
    words, cost = estimate(text)
    print(f"{words} מילים, עלות משוערת {cost:.2f}$")
    if not yes:
        print("לא נשלח. הרץ שוב עם --yes כדי לשלוח ל-Pangram.")
        return
    t = call("POST", "/task", {"text": text, "model": model, "public_dashboard_link": False})
    tid = t.get("task_id") or t.get("id")
    for _ in range(60):
        res = call("GET", "/task/" + tid)
        if res.get("stage") == "STAGE_SUCCESS":
            if out_file:
                json.dump([{"start": w.get("start_index"), "end": w.get("end_index"), "score": w.get("ai_assistance_score"), "text": w.get("text")} for w in flagged(res)], open(out_file, "w"), ensure_ascii=False, indent=1)
                print(f"נשמרו הקטעים החשודים ב-{out_file}")
            return report(res)
        if res.get("stage") == "STAGE_FAILED": sys.exit("נכשל: " + str(res.get("headline")))
        time.sleep(1.5)
    sys.exit("timeout")

if __name__ == "__main__":
    main()
