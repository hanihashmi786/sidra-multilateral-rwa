# -*- coding: utf-8 -*-
"""为 MIZAN v0.2 新增能力注入五语 i18n 键；同时修正币种与付费文案。"""
import io, re

P = r"F:/WorkBuddy/sidra-multilateral-rwa/app/i18n.js"

T = {
"zh": {
 "hdr.disconnect": "断开钱包",
 "err.libload": "依赖脚本加载失败，请刷新页面或检查网络。",
 "net.warn": "当前网络 chainId {x} 与目标 {y} 不符，交易可能失败。",
 "net.switch": "切换 / 添加网络", "net.switched": "已切换到目标网络",
 "net.added": "网络已添加，请确认钱包已切换", "net.fail": "切换失败：",
 "net.f.name": "网络名称", "net.f.chainid": "目标 chainId", "net.f.current": "当前 chainId",
 "net.f.rpc": "RPC 地址", "net.f.symbol": "原生代币", "net.f.explorer": "区块浏览器",
 "net.real.title": "目标网络 · Sidra Chain",
 "net.real.hint": "参数来自 ChainList、chainid.network 与 Sidra 官方节点仓库。官方目前没有公开测试网，请勿使用占位地址。",
 "net.eco.title": "区域代表 / 节点",
 "net.eco.desc": "五国团队与节点招募由治理流程推进，当前版本不预置任何节点；链上记录可在区块浏览器核对。",
 "net.explorer": "打开区块浏览器 ↗",
 "msg.localdeploy": "部署记录指向本地测试链 chainId {x}，目标网络为 {y}；当前地址在主网不可用，请部署后再交易。",
 "msg.localdeploy.short": "本地测试地址", "msg.orderindexfail": "链下记账失败：",
 "st.onlymine": "只看我的",
 "att.hashfile.title": "①-B 本地文件生成哈希", "att.hashfile.label": "选择文件（不上传）",
 "att.hashfile.btn": "计算 SHA-256",
 "att.hashfile.hint": "文件只在你的浏览器本地计算哈希，不会上传到平台。",
 "att.hashfile.nofile": "请先选择文件",
 "att.hashfile.nosubtle": "当前环境不支持浏览器哈希计算，请使用 localhost 或 HTTPS 打开",
 "att.hashfile.done": "已为 {x} 生成哈希并填入输入框", "att.hashfile.fail": "计算失败：",
 "disp.f.countdown": "超时倒计时", "disp.timeout.due": "已超时，买方可申请退款",
 "disp.timeout.left": "剩余 {x}",
 "rec.fee": "服务费", "rec.tx": "交易",
 "rec.st.created": "已创建", "rec.st.funded": "已锁定", "rec.st.disputed": "争议中",
 "rec.st.released": "已释放", "rec.st.refunded": "已退款",
 "mine.saved": "已保存到你的浏览器本地，平台不可见", "mine.savefail": "保存失败：",
 "mine.cleared": "已清空本地内容",
 "set.theme.title": "显示主题", "set.theme.dark": "深色", "set.theme.light": "浅色",
 "set.theme.system": "跟随系统", "set.version.title": "版本与免责声明",
 "set.version.desc": "当前版本：演示骨架 v0.2 · 合约未经审计，仅供链上结算流程验证。使用前请阅读用户须知与隐私保护条款。",
},
"en": {
 "hdr.disconnect": "Disconnect wallet",
 "err.libload": "Dependency script failed to load. Refresh the page or check your connection.",
 "net.warn": "Current chainId {x} does not match the target {y}; transactions may fail.",
 "net.switch": "Switch / add network", "net.switched": "Switched to the target network",
 "net.added": "Network added; confirm the wallet switched", "net.fail": "Switch failed: ",
 "net.f.name": "Network", "net.f.chainid": "Target chainId", "net.f.current": "Current chainId",
 "net.f.rpc": "RPC URL", "net.f.symbol": "Native token", "net.f.explorer": "Block explorer",
 "net.real.title": "Target network · Sidra Chain",
 "net.real.hint": "Parameters verified from ChainList, chainid.network and the official Sidra node repo. No public testnet exists; do not use placeholder addresses.",
 "net.eco.title": "Regional representatives / nodes",
 "net.eco.desc": "The five-country team and node recruitment follow governance; this version pre-configures no nodes. On-chain records can be checked in the block explorer.",
 "net.explorer": "Open block explorer ↗",
 "msg.localdeploy": "Deployment record points to local test chain {x}; target is {y}. These addresses are not usable on mainnet — deploy before transacting.",
 "msg.localdeploy.short": "Local test addresses", "msg.orderindexfail": "Off-chain index write failed: ",
 "st.onlymine": "Only mine",
 "att.hashfile.title": "1B. Generate a hash from a local file", "att.hashfile.label": "Choose a file (not uploaded)",
 "att.hashfile.btn": "Compute SHA-256",
 "att.hashfile.hint": "The file stays in your browser; the hash is computed locally and nothing is uploaded.",
 "att.hashfile.nofile": "Choose a file first",
 "att.hashfile.nosubtle": "Browser hashing is unavailable here; open over localhost or HTTPS",
 "att.hashfile.done": "Hash generated for {x} and filled in", "att.hashfile.fail": "Hash failed: ",
 "disp.f.countdown": "Timeout countdown", "disp.timeout.due": "Timed out; buyer may request a refund",
 "disp.timeout.left": "{x} remaining",
 "rec.fee": "Service fee", "rec.tx": "Tx",
 "rec.st.created": "Created", "rec.st.funded": "Funded", "rec.st.disputed": "In dispute",
 "rec.st.released": "Released", "rec.st.refunded": "Refunded",
 "mine.saved": "Saved in your browser only; not visible to the platform", "mine.savefail": "Save failed: ",
 "mine.cleared": "Local content cleared",
 "set.theme.title": "Display theme", "set.theme.dark": "Dark", "set.theme.light": "Light",
 "set.theme.system": "Follow system", "set.version.title": "Version & disclaimer",
 "set.version.desc": "Current version: demo skeleton v0.2 · Contracts unaudited, for settlement-flow verification only. Read the user notice and privacy notice before use.",
},
"ar": {
 "hdr.disconnect": "فصل المحفظة",
 "err.libload": "فشل تحميل مكتبة التبعية، يرجى تحديث الصفحة أو التحقق من الشبكة.",
 "net.warn": "معرّف الشبكة الحالي {x} لا يطابق الهدف {y}؛ قد تفشل المعاملات.",
 "net.switch": "تبديل الشبكة أو إضافتها", "net.switched": "تم التبديل إلى الشبكة المستهدفة",
 "net.added": "تمت إضافة الشبكة، يرجى التأكد من تبديل المحفظة", "net.fail": "فشل التبديل: ",
 "net.f.name": "اسم الشبكة", "net.f.chainid": "معرّف السلسلة الهدف", "net.f.current": "معرّف السلسلة الحالي",
 "net.f.rpc": "عنوان RPC", "net.f.symbol": "الرمز الأصلي", "net.f.explorer": "مستكشف الكتل",
 "net.real.title": "الشبكة المستهدفة · Sidra Chain",
 "net.real.hint": "تم التحقق من المعلمات عبر ChainList وchainid.network ومستودع العقدة الرسمي لـ Sidra. لا توجد شبكة اختبار عامة؛ لا تستخدم عناوين تجريبية.",
 "net.eco.title": "الممثلون الإقليميون / العقد",
 "net.eco.desc": "يتم تجنيد الفريق الخماسي والعقد عبر الحوكمة، ولا توجد عقدة مُعدّة مسبقاً في هذه النسخة؛ يمكن التحقق من السجلات عبر مستكشف الكتل.",
 "net.explorer": "فتح مستكشف الكتل ↗",
 "msg.localdeploy": "سجل النشر يشير إلى سلسلة اختبار محلية {x} والهدف {y}؛ هذه العناوين غير صالحة على الشبكة الرئيسية، انشر العقود أولاً.",
 "msg.localdeploy.short": "عناوين اختبار محلية", "msg.orderindexfail": "فشل التسجيل خارج السلسلة: ",
 "st.onlymine": "خاص بي فقط",
 "att.hashfile.title": "١-ب إنشاء تجزئة من ملف محلي", "att.hashfile.label": "اختر ملفاً (لن يُرفع)",
 "att.hashfile.btn": "حساب SHA-256",
 "att.hashfile.hint": "تُحسب التجزئة محلياً في متصفحك فقط، ولا تُرفع الملفات إلى المنصة.",
 "att.hashfile.nofile": "اختر ملفاً أولاً",
 "att.hashfile.nosubtle": "حساب التجزئة غير متاح هنا، افتح الصفحة عبر localhost أو HTTPS",
 "att.hashfile.done": "تم توليد التجزئة لـ {x} وإدراجها", "att.hashfile.fail": "فشل الحساب: ",
 "disp.f.countdown": "العد التنازلي للمهلة", "disp.timeout.due": "انقضت المهلة، يمكن للمشتري طلب الاسترداد",
 "disp.timeout.left": "المتبقي {x}",
 "rec.fee": "رسوم الخدمة", "rec.tx": "المعاملة",
 "rec.st.created": "أُنشئ", "rec.st.funded": "ممول", "rec.st.disputed": "قيد النزاع",
 "rec.st.released": "مُحرَّر", "rec.st.refunded": "مُسترد",
 "mine.saved": "تم الحفظ في متصفحك محلياً، والمنصة لا تراه", "mine.savefail": "فشل الحفظ: ",
 "mine.cleared": "تم مسح المحتوى المحلي",
 "set.theme.title": "سمة العرض", "set.theme.dark": "داكن", "set.theme.light": "فاتح",
 "set.theme.system": "حسب النظام", "set.version.title": "الإصدار وإخلاء المسؤولية",
 "set.version.desc": "الإصدار الحالي: هيكل تجريبي v0.2 · العقود غير مدققة، للتحقق من تدفق التسوية فقط. اقرأ إشعار المستخدم وسياسة الخصوصية قبل الاستخدام.",
},
"fr": {
 "hdr.disconnect": "Déconnecter le portefeuille",
 "err.libload": "Échec du chargement de la bibliothèque ; actualisez la page ou vérifiez le réseau.",
 "net.warn": "Le chainId actuel {x} ne correspond pas à la cible {y} ; les transactions peuvent échouer.",
 "net.switch": "Changer / ajouter le réseau", "net.switched": "Réseau cible activé",
 "net.added": "Réseau ajouté ; vérifiez le basculement du portefeuille", "net.fail": "Échec du changement : ",
 "net.f.name": "Réseau", "net.f.chainid": "ChainId cible", "net.f.current": "ChainId actuel",
 "net.f.rpc": "URL RPC", "net.f.symbol": "Jeton natif", "net.f.explorer": "Explorateur de blocs",
 "net.real.title": "Réseau cible · Sidra Chain",
 "net.real.hint": "Paramètres vérifiés via ChainList, chainid.network et le dépôt officiel du nœud Sidra. Aucun testnet public ; n'utilisez pas d'adresses fictives.",
 "net.eco.title": "Représentants régionaux / nœuds",
 "net.eco.desc": "L'équipe cinq pays et le recrutement des nœuds suivent la gouvernance ; aucune préconfiguration dans cette version. Les inscriptions sont vérifiables via l'explorateur.",
 "net.explorer": "Ouvrir l'explorateur de blocs ↗",
 "msg.localdeploy": "Le dossier de déploiement pointe vers la chaîne locale {x} ; cible {y}. Adresses inutilisables sur le réseau principal : déployez avant de transiger.",
 "msg.localdeploy.short": "Adresses de test locales", "msg.orderindexfail": "Échec de l'indexation hors chaîne : ",
 "st.onlymine": "Mes seules",
 "att.hashfile.title": "1B. Générer un hachage depuis un fichier local", "att.hashfile.label": "Choisir un fichier (non téléversé)",
 "att.hashfile.btn": "Calculer SHA-256",
 "att.hashfile.hint": "Le fichier reste dans votre navigateur ; aucun envoi à la plateforme.",
 "att.hashfile.nofile": "Choisissez d'abord un fichier",
 "att.hashfile.nosubtle": "Hachage navigateur indisponible ; ouvrez via localhost ou HTTPS",
 "att.hashfile.done": "Hachage généré pour {x} et inséré", "att.hashfile.fail": "Échec du calcul : ",
 "disp.f.countdown": "Compte à rebours", "disp.timeout.due": "Délai dépassé ; l'acheteur peut demander un remboursement",
 "disp.timeout.left": "{x} restants",
 "rec.fee": "Frais de service", "rec.tx": "Tx",
 "rec.st.created": "Créé", "rec.st.funded": "Financé", "rec.st.disputed": "En litige",
 "rec.st.released": "Libéré", "rec.st.refunded": "Remboursé",
 "mine.saved": "Enregistré dans votre navigateur ; invisible pour la plateforme", "mine.savefail": "Échec de l'enregistrement : ",
 "mine.cleared": "Contenu local effacé",
 "set.theme.title": "Thème d'affichage", "set.theme.dark": "Sombre", "set.theme.light": "Clair",
 "set.theme.system": "Selon le système", "set.version.title": "Version et avertissement",
 "set.version.desc": "Version actuelle : squelette démo v0.2 · Contrats non audités, uniquement pour vérifier le flux de règlement. Lisez les conditions et la politique de confidentialité avant utilisation.",
},
"de": {
 "hdr.disconnect": "Wallet trennen",
 "err.libload": "Abhängigkeitsskript konnte nicht geladen werden; bitte aktualisieren oder Netzwerk prüfen.",
 "net.warn": "Aktuelle ChainId {x} entspricht nicht dem Ziel {y}; Transaktionen können scheitern.",
 "net.switch": "Netz wechseln / hinzufügen", "net.switched": "Zum Zielnetz gewechselt",
 "net.added": "Netz hinzugefügt; Wechsel im Wallet bestätigen", "net.fail": "Wechsel fehlgeschlagen: ",
 "net.f.name": "Netzwerk", "net.f.chainid": "Ziel-ChainId", "net.f.current": "Aktuelle ChainId",
 "net.f.rpc": "RPC-URL", "net.f.symbol": "Native Token", "net.f.explorer": "Block-Explorer",
 "net.real.title": "Zielnetzwerk · Sidra Chain",
 "net.real.hint": "Parameter aus ChainList, chainid.network und offiziellem Sidra-Node-Repo verifiziert. Kein öffentliches Testnet verfügbar; keine Platzhalteradressen verwenden.",
 "net.eco.title": "Regionale Vertreter / Nodes",
 "net.eco.desc": "Fünf-Länder-Team und Node-Rekrutierung laufen über Governance; diese Version enthält keine vorkonfigurierten Nodes. On-Chain-Einträge sind im Explorer prüfbar.",
 "net.explorer": "Block-Explorer öffnen ↗",
 "msg.localdeploy": "Deploy-Eintrag verweist auf lokale Testkette {x}, Ziel ist {y}; diese Adressen sind im Mainnet nicht nutzbar – erst deployen.",
 "msg.localdeploy.short": "Lokale Testadressen", "msg.orderindexfail": "Off-Chain-Indexierung fehlgeschlagen: ",
 "st.onlymine": "Nur meine",
 "att.hashfile.title": "1B. Hash aus lokaler Datei erzeugen", "att.hashfile.label": "Datei wählen (kein Upload)",
 "att.hashfile.btn": "SHA-256 berechnen",
 "att.hashfile.hint": "Die Datei bleibt im Browser; nur lokal gehasht, nichts hochgeladen.",
 "att.hashfile.nofile": "Zuerst eine Datei auswählen",
 "att.hashfile.nosubtle": "Browser-Hashing nicht verfügbar; über localhost oder HTTPS öffnen",
 "att.hashfile.done": "Hash für {x} erzeugt und eingefügt", "att.hashfile.fail": "Berechnung fehlgeschlagen: ",
 "disp.f.countdown": "Timeout-Countdown", "disp.timeout.due": "Abgelaufen; Käufer kann Rückerstattung beantragen",
 "disp.timeout.left": "Noch {x}",
 "rec.fee": "Servicegebühr", "rec.tx": "Tx",
 "rec.st.created": "Erstellt", "rec.st.funded": "Finanziert", "rec.st.disputed": "Im Streit",
 "rec.st.released": "Freigegeben", "rec.st.refunded": "Erstattet",
 "mine.saved": "Nur lokal im Browser gespeichert; für die Plattform unsichtbar", "mine.savefail": "Speichern fehlgeschlagen: ",
 "mine.cleared": "Lokale Inhalte gelöscht",
 "set.theme.title": "Anzeigethema", "set.theme.dark": "Dunkel", "set.theme.light": "Hell",
 "set.theme.system": "Systemeinstellung", "set.version.title": "Version & Haftungsausschluss",
 "set.version.desc": "Aktuelle Version: Demo-Gerüst v0.2 · Verträge nicht auditiert, nur zur Prüfung des Abrechnungsablaufs. Vor Nutzung Nutzungshinweise und Datenschutz lesen.",
},
}

# 已有键的精确改值（币种 ETH -> SDA；付费文案加原生币变量）
REPLACE = {
 "st.amount": {
  "zh": "结算金额 (SDA)", "en": "Settlement amount (SDA)",
  "ar": "مبلغ التسوية (SDA)", "fr": "Montant du règlement (SDA)", "de": "Abrechnungsbetrag (SDA)",
 },
 "msg.payfee": {
  "zh": "支付服务费 {x} {y}", "en": "Pay service fee {x} {y}",
  "ar": "دفع رسوم الخدمة {x} {y}", "fr": "Payer les frais de service {x} {y}", "de": "Servicegebühr zahlen {x} {y}",
 },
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
assert set(ranges) == set(T), sorted(ranges)
for lg, r in ranges.items():
    assert r[1] is not None, lg

# 1) 替换已有键
for key, vals in REPLACE.items():
    pat = re.compile(r'("' + re.escape(key) + r'"\s*:\s*)"((?:[^"\\]|\\.)*)"')
    for lg, val in vals.items():
        a, b = ranges[lg]
        found = False
        for i in range(a, b + 1):
            if '"' + key + '"' in lines[i]:
                new, n = pat.subn(lambda m: m.group(1) + '"' + esc(val) + '"', lines[i])
                if n:
                    lines[i] = new; found = True; break
        if not found:
            raise SystemExit("key not found: %s/%s" % (lg, key))

# 2) 在语言块结束前注入新键（自后向前，避免行号漂移）
added = 0
for lg in sorted(ranges, key=lambda x: -ranges[x][0]):
    a, b = ranges[lg]
    # 确保上一行有逗号
    j = b - 1
    while j >= a and not lines[j].strip():
        j -= 1
    if j >= a and re.search(r'"\s*$', lines[j]) and not lines[j].rstrip().endswith(","):
        lines[j] = lines[j].rstrip() + ",\n"
    block = ['      "%s": "%s",\n' % (k, esc(v)) for k, v in T[lg].items()]
    lines[b:b] = block
    added += len(block)

with io.open(P, "w", encoding="utf-8") as f:
    f.writelines(lines)
print("injected %d keys across 5 languages; replaced %d existing keys" % (added, len(REPLACE) * 5))
