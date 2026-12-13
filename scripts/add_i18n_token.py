# -*- coding: utf-8 -*-
"""补充写令牌输入框的 4 个五语键。"""
import io, re

P = r"F:/WorkBuddy/sidra-multilateral-rwa/app/i18n.js"
T = {
 "zh": {"set.token.title": "写令牌（可选）", "set.token.save": "保存",
        "set.token.hint": "仅当后端启用 MIZAN_WRITE_TOKEN 时需要；令牌只存当前会话，刷新后需重新输入。",
        "set.token.saved": "已保存到当前会话"},
 "en": {"set.token.title": "Write token (optional)", "set.token.save": "Save",
        "set.token.hint": "Only needed when the backend sets MIZAN_WRITE_TOKEN; stored for this session only and must be re-entered after refresh.",
        "set.token.saved": "Saved for this session"},
 "ar": {"set.token.title": "رمز الكتابة (اختياري)", "set.token.save": "حفظ",
        "set.token.hint": "مطلوب فقط عند تفعيل MIZAN_WRITE_TOKEN على الخادم؛ يُحفظ للجلسة الحالية فقط ويجب إعادة إدخاله بعد التحديث.",
        "set.token.saved": "تم الحفظ للجلسة الحالية"},
 "fr": {"set.token.title": "Jeton d'écriture (facultatif)", "set.token.save": "Enregistrer",
        "set.token.hint": "Uniquement si le backend définit MIZAN_WRITE_TOKEN ; conservé pour la session et à ressaisir après actualisation.",
        "set.token.saved": "Enregistré pour la session"},
 "de": {"set.token.title": "Schreib-Token (optional)", "set.token.save": "Speichern",
        "set.token.hint": "Nur nötig, wenn der Backend MIZAN_WRITE_TOKEN setzt; nur für diese Sitzung gespeichert, nach Aktualisierung erneut eingeben.",
        "set.token.saved": "Für diese Sitzung gespeichert"},
}
def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")

lines = io.open(P, encoding="utf-8").readlines()
lang_re = re.compile(r'^    (zh|en|ar|fr|de):\s*\{')
close_re = re.compile(r'^    \},?\s*$')
ranges = {}
lang = None
for i, l in enumerate(lines):
    m = lang_re.match(l)
    if m:
        lang = m.group(1); ranges[lang] = [i, None]; continue
    if lang and close_re.match(l):
        ranges[lang][1] = i; lang = None
assert set(ranges) == set(T)
for lg in sorted(ranges, key=lambda x: -ranges[x][0]):
    a, b = ranges[lg]
    j = b - 1
    while j >= a and not lines[j].strip(): j -= 1
    if re.search(r'"\s*$', lines[j]) and not lines[j].rstrip().endswith(","):
        lines[j] = lines[j].rstrip() + ",\n"
    lines[b:b] = ['      "%s": "%s",\n' % (k, esc(v)) for k, v in T[lg].items()]
with io.open(P, "w", encoding="utf-8") as f:
    f.writelines(lines)
print("injected 20 token keys")
