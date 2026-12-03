# pangram-check

סקיל ל-Claude Code שבודק טיוטה ב-Pangram (גלאי טקסט AI) לפני פרסום. הוא מעריך עלות ועוצר, שולח רק אחרי אישור, ומציג את הקטעים החשודים ביותר במקום ציון אחד.

## התקנה
```
git clone https://github.com/guycoful/pangram-check.git
mkdir -p ~/.claude/skills/pangram-check
cp -r pangram-check/SKILL.md pangram-check/scripts ~/.claude/skills/pangram-check/
```
מפתח API: מקבלים בחשבון Pangram שלכם וכותבים אותו לקובץ בהרשאות 600 (`chmod 600 ~/.pangram_key`), או במשתנה סביבה `PANGRAM_API_KEY`. המפתח לא נכנס לריפו ולא לצ'אט.

## שימוש
```
python3 scripts/pangram_check.py פוסט.txt            # עלות בלבד, לא נשלח
python3 scripts/pangram_check.py --yes פוסט.txt      # שולח (0.05$ ל-100 מילים)
python3 scripts/pangram_check.py --yes --first 100 פוסט.txt   # 100 המילים הראשונות בלבד
```

## בלי לשלם
```
python3 scripts/pangram_check.py --free פוסט.txt   # מדפיס לפי תקציב 20 הקרדיטים היומי להדבקה ב-pangram.com
python3 scripts/pangram_check.py --record 1         # אחרי ההדבקה
```

## הגבלות
- עברית אינה ברשימת השפות הרשמית של Pangram. תוצאה בעברית היא אינדיקציה, לא פסק דין.
- ציון AI גבוה אינו מנבא כישלון בפרסום. הגלאי מגיב למבנה מסודר של הטקסט.
- בטקסט קצר הגלאי עשוי להחזיר קטע אחד, ואז אי אפשר לדעת איפה הבעיה.
- הסקריפט נבדק עד כה על שתי ריצות חיות (3.12.2026) ועל תשובה מדומה. הוא מקור פתוח ואינו קשור ל-Pangram.
