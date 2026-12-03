# PANGRAM-CHECK Skill

> בדיקת טיוטה בגלאי AI לפני פרסום. יודע כמה זה עולה, לא שולח בלי אישור, ומראה איפה הבעיה.

**Built by [Guy Cohen](https://www.linkedin.com/in/guycohen-ai/) - AI consultant, Israel.**

## מה זה עושה

`PANGRAM-CHECK` הוא סקיל שבודק טקסט ב-[Pangram](https://www.pangram.com), גלאי טקסט AI, לפני שמפרסמים. במקום ציון אחד הוא מחזיר:

- **סיווג**: AI / Human / Mixed, עם השברים (AI, בסיוע AI, אנושי)
- **הקטעים החשודים ביותר**, כל אחד עם ציון וביטחון, כדי לדעת מה לשכתב ומה לא לגעת
- **עלות מראש**: הסקריפט מחשב כמה בדיקה תעלה, עוצר, ושולח רק אחרי שאישרתם
- **מצב חינמי**: מחשב כמה מ-20 הקרדיטים היומיים באתר נשארו, ומכין את הטקסט להדבקה

## למה זה דרוש

ציון של גלאי נראה כמו פסק דין, ואינו כזה. בשני נוסחים של אותו פוסט, הנוסח המסודר והמלוטש יצא **AI 100%**, והנוסח שנפתח במשפט אמיתי שנאמר בהדרכה יצא **אנושי 100%**. מצד שני, פוסט שהצליח מאוד אצלי יצא גם הוא 100% AI, כך שציון גבוה לא ניבא כישלון. הסקיל נועד לתת סימן איפה להסתכל, ולא לתת תחושת ביטחון מדומה.

## חשוב לדעת לפני שמתחילים

- **עברית אינה ברשימת השפות הרשמית של Pangram** (24 שפות, בהן ערבית, פרסית ואורדו). התוצאה בעברית היא אינדיקציה, לא פסק דין. נבדק בעמוד השפות של Pangram, 3.12.2026.
- **ה-API בתשלום**: 0.05$ ל-100 מילים. המינימום לבדיקה הוא 50 מילים.
- **הבדיקה החינמית נעשית באתר**: 20 קרדיטים ליום, קרדיט הוא 100 מילים, כלומר עד 2,000 מילים ביום. בעמודי Pangram לא מצוין ש-API כלול בחינם.
- **המפתח שלכם נשאר אצלכם.** הסקריפט קורא אותו ממשתנה סביבה או מקובץ מקומי, ולא כותב אותו לשום מקום.

## התקנה ל-Claude Code כתוסף (מומלץ)

בתוך Claude Code:

```
/plugin marketplace add guycoful/pangram-check
/plugin install pangram-check@pangram-check
```

## התקנה ידנית ל-Claude Code

```bash
mkdir -p ~/.claude/skills/pangram-check/scripts
curl -o ~/.claude/skills/pangram-check/SKILL.md \
  https://raw.githubusercontent.com/guycoful/pangram-check/main/skills/pangram-check/SKILL.md
curl -o ~/.claude/skills/pangram-check/scripts/pangram_check.py \
  https://raw.githubusercontent.com/guycoful/pangram-check/main/skills/pangram-check/scripts/pangram_check.py
```

אחרי שהקבצים במקום, פתחו שיחה חדשה ב-Claude Code. הסקיל יזוהה אוטומטית.

## התקנה ל-Codex

```bash
mkdir -p ~/.codex/agents/pangram-check
curl -o ~/.codex/agents/pangram-check/AGENTS.md \
  https://raw.githubusercontent.com/guycoful/pangram-check/main/AGENTS.md
```

## מפתח API (רק למצב בתשלום)

מקבלים מפתח בחשבון Pangram שלכם ושומרים אותו אצלכם:

```bash
echo "המפתח_שלכם" > ~/.pangram_key && chmod 600 ~/.pangram_key
```

או `export PANGRAM_API_KEY=...`. לא מדביקים מפתח בצ'אט ולא בריפו.

## שימוש

```
בדוק את הפוסט הזה ב-Pangram: <טקסט או קובץ>
```

או ישירות:

```bash
python3 pangram_check.py פוסט.txt                        # מדפיס עלות בלבד, לא שולח
python3 pangram_check.py --yes פוסט.txt                  # שולח ל-API (0.05$ ל-100 מילים)
python3 pangram_check.py --yes --first 100 פוסט.txt      # 100 המילים הראשונות בלבד
python3 pangram_check.py --free פוסט.txt                 # מצב חינמי: בלי API
python3 pangram_check.py --record 1                      # אחרי שהדבקתם באתר, מעדכן את המונה
```

## דוגמת ריצה

```
$ python3 pangram_check.py --yes פוסט.txt
84 מילים, עלות משוערת 0.05$
סיווג: Human | גרסה 4.1
AI 0% | בסיוע AI 0% | אנושי 100%

5 הקטעים הכי חשודים (לשכתב קודם אותם):
- Human Written | ציון 0.00 | ביטחון Low | 4 מילים
  זה קורה כל פעם.
...
```

טקסט ארוך שחוזר כקטע אחד (למשל 207 מילים בבדיקה אחת שלי) לא מראה איפה הבעיה. אז בודקים פסקה אחת בכל פעם.

## תיקון ובדיקה חוזרת עם humanizer (אופציונלי)

אם מותקן אצלכם סקיל `humanizer` של Siqi Chen (רישיון MIT, אינו חלק מהריפו הזה), הסקיל יכול לשכתב רק את הקטעים החשודים ולבדוק שוב:

```bash
python3 pangram_check.py --yes --flagged-out flagged.json פוסט.txt
```

הקובץ מכיל רק קטעים עם ציון 0.5 ומעלה. את הקטעים האלה מעבירים ל-humanizer, לא את כל הטקסט. מרכיבים ובודקים שוב, עד שני סבבים.

מחיר: כל בדיקה חוזרת עולה 5 סנט ל-100 מילים (או קרדיט אחד בשכבה החינמית). אין ערובה שהציון ירד. בנסיון אחד שלי ליטוש מעל נוסח כבר טוב העלה את הציון. הציון הוא סימן, והמבחן הסופי הוא שאתם קוראים ושואלים אם זה נשמע כמוכם.

## מצב חינמי

```
$ python3 pangram_check.py --free פוסט.txt
נוצלו היום 0/20 קרדיטים, נשארו 20 (כ-2000 מילים).
הטקסט: 84 מילים = 1 קרדיטים.
הדבק ב-pangram.com (Try it free) את 84 המילים הבאות, ואז הרץ --record 1:
...
```

האתר: [pangram.com](https://www.pangram.com). לא נבדק בעמודים הרשמיים אם נדרשת הרשמה בשכבה החינמית.

## מה נבדק ומה לא

הסקריפט רץ על שתי בדיקות חיות ב-3.12.2026 ועל תשובה מדומה לפי התיעוד. התקנה כתוסף דרך `/plugin` לא נבדקה.

## סקילים אחרים שלי

- [validate-skill](https://github.com/guycoful/validate-skill) - ולידציה לתוצרי AI
- [negotiate-skill](https://github.com/guycoful/negotiate-skill) - יועץ משא ומתן
- [aeo-skill](https://github.com/guycoful/aeo-skill) - אופטימיזציה למנועי AI
- [claude-mistakes-kit](https://github.com/guycoful/claude-mistakes-kit) - ערכת טיפול בטעויות

## רישיון

MIT. אין קשר בין הסקיל ל-Pangram.
