#!/usr/bin/env python3
"""Make the booking form for the new site: add Chinese + Japanese, new prices, page language."""
import json, re, sys
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()

ZH_JA = {
 'topbarTag': ('芽庄 Ton Dan 街 37 号 · 游客洗衣服务', 'ニャチャン トンダン通り37番地 · 旅行者向けランドリー'),
 'bagPillLabel': ('洗衣袋', 'ランドリーバッグ'),
 'eyebrow': ('在线预约服务', 'オンライン予約'),
 'heroTitle': ('行李更轻松，<br><em>假期更惬意。</em>', 'スーツケースは軽く、<br><em>旅はもっと快適に。</em>'),
 'heroSub': ('选择服务并留下酒店地址——我们上门取衣、洗净后送回给您。', 'サービスを選んでホテルの住所を入力するだけ。集荷・洗濯・お届けまでおまかせください。'),
 'heroStepsTitle': ('简单三步', 'かんたん3ステップ'),
 'heroStep1': ('选择服务和数量', 'サービスと量を選ぶ'),
 'heroStep2': ('加入洗衣袋', 'バッグに追加'),
 'heroStep3': ('留下取衣信息', '集荷情報を入力'),
 'sectionLabel': ('选择服务', 'サービスを選ぶ'),
 'sectionHint': ('价格按 Blue Laundry 现行价目表计算。一次可预约多项服务。', '料金は Blue Laundry の最新料金表に基づきます。複数のサービスを一度に注文できます。'),
 'cachGiat': ('洗涤方式', '洗い方'),
 'batBuocChon': ('必选', '必須'),
 'sortRiengName': ('白色衣物单独洗', '白い衣類を分けて洗う'),
 'sortRiengSub': ('分开洗，不串色 · 每次 +40,000 越南盾', '色移りを防ぐ分け洗い · 1回 +40,000ドン'),
 'sortChungName': ('全部一起洗', 'すべて一緒に洗う'),
 'sortChungSub': ('不分开 · 0 越南盾', '分けない · 0ドン'),
 'addToBagBtn': ('加入洗衣袋', 'バッグに追加'),
 'addHintText': ('添加前请先选择洗涤方式。', '追加する前に洗い方を選んでください。'),
 'addedNote': ('已加入洗衣袋 {n} 次——点击可继续添加', 'バッグに{n}回追加済み — タップで追加'),
 'bagTitle': ('您的洗衣袋', 'あなたのランドリーバッグ'),
 'bagSub': ('您已选择的服务', '選択したサービス'),
 'bagEmptyText': ('洗衣袋是空的。<br>请选择一项服务开始。', 'バッグは空です。<br>サービスを選んで始めましょう。'),
 'deliveryFeeLabel': ('上门取送费', '集荷・配達料'),
 'deliveryFeeNote': ('取送费可能因距离而变化', '配達料は距離によって変わる場合があります'),
 'totalLabel': ('合计', '合計'),
 'checkoutBtn': ('去下单', '注文へ進む'),
 'mobileBarUnit': ('项服务', '件のサービス'),
 'orderBtn': ('下单', '注文する'),
 'footerNote': ('Blue Laundry · 芽庄市 Loc Tho 坊 Ton Dan 街 37 号 · 电话 +84 33 718 2881', 'Blue Laundry · ニャチャン市ロックトー区 トンダン通り37番地 · 電話 +84 33 718 2881'),
 'modalTitle': ('取衣信息', '集荷情報'),
 'modalSub': ('我们会联系您确认取衣时间。', '集荷時間の確認のためご連絡いたします。'),
 'labelName': ('姓名', 'お名前'),
 'placeholderName': ('您的姓名', 'お名前を入力'),
 'labelContactVia': ('联系方式', '連絡方法'),
 'methodPhone': ('电话', '電話'),
 'placeholderContact': ('电话号码 / 联系 ID', '電話番号 / 連絡先ID'),
 'placeholderContactPhone': ('电话号码', '電話番号'),
 'placeholderContactWhatsapp': ('WhatsApp 号码', 'WhatsApp 番号'),
 'placeholderContactKakao': ('KakaoTalk ID', 'KakaoTalk ID'),
 'labelAddress': ('地址或酒店', '住所またはホテル'),
 'placeholderAddress': ('酒店名称、房间号或详细地址', 'ホテル名、部屋番号、または住所'),
 'labelNote': ('备注', 'メモ'),
 'optionalTag': ('（选填）', '（任意）'),
 'placeholderNote': ('例如：下午 2 点后取衣，有污渍需注意……', '例：14時以降に集荷、気になるシミあり など'),
 'submitBtn': ('提交订单', '注文を送信'),
 'submitting': ('正在发送……', '送信中...'),
 'formErrorRequired': ('请填写所有必填信息。', '必須項目をすべて入力してください。'),
 'formErrorNetwork': ('订单发送失败。请检查网络后重试。', '注文を送信できませんでした。接続を確認して再度お試しください。'),
 'successTitle': ('订单已提交！', 'ご注文を受け付けました！'),
 'successSub': ('Blue Laundry 已收到您的信息，将尽快联系您确认取衣时间。', 'Blue Laundry が情報を受け取りました。集荷時間の確認のため、まもなくご連絡します。'),
 'successClose': ('完成', '完了'),
 'sortRiengTag': ('白色衣物单独洗（+40,000 越南盾）', '白い衣類を分け洗い（+40,000ドン）'),
 'sortChungTag': ('一起洗', '一緒に洗う'),
 'summarySortRieng': ('，白衣单洗', '、白物分け洗い'),
 'summarySortChung': ('，一起洗', '、一緒に洗う'),
 'summaryDeliveryNote': ('（可能因距离而变化）', '（距離により変動あり）'),
 'unitLabelKg': ('重量（公斤）', '重さ（kg）'),
 'unitNoteKg': ('最少 1 公斤', '最低 1kg'),
 'unitLabelQtyPrefix': ('数量（', '数量（'),
 'unitNoteMinPrefix': ('最少 ', '最低 '),
 'unitLabelOrders': ('次数', '回数'),
 'unitNoteUnder2kg': ('每次 2 公斤以内', '1回 2kg 未満'),
 'perLabel': ('每', '/ '),
 'removeLabel': ('删除', '削除'),
}
SVC = {
 'wash-under2': dict(nameZh='洗涤烘干（2 公斤以内）', nameJa='洗濯・乾燥（2kg未満）', unitZh='次', unitJa='回',
                     descZh='适合少量衣物。', descJa='少量の衣類に最適です。'),
 'wash-over2': dict(nameZh='洗涤烘干（2 公斤以上）', nameJa='洗濯・乾燥（2kg以上）', unitZh='公斤', unitJa='kg',
                    descZh='按公斤计价，不限重量。', descJa='kg単位の料金、重さの上限なし。'),
 'wash-bedding': dict(nameZh='被子、床单清洗', nameJa='布団・シーツ洗い', unitZh='公斤', unitJa='kg',
                      descZh='被子、床单、枕头——单独清洗，按公斤计价。', descJa='布団・シーツ・枕 — 別洗い、kg単位の料金。'),
 'iron': dict(nameZh='熨烫', nameJa='アイロンがけ', unitZh='件', unitJa='枚',
              descZh='逐件熨平衣物。', descJa='1枚ずつきれいにアイロンをかけます。'),
 'shoes': dict(nameZh='洗鞋', nameJa='靴のクリーニング', unitZh='双', unitJa='足',
               descZh='清洁并去除鞋子异味。', descJa='靴の洗浄と消臭。'),
}
LANGS = "['vi', 'en', 'ko', 'ru', 'zh', 'ja']"

def must(old, new, count=1):
    global h
    if h.count(old) < 1:
        sys.exit('NOT FOUND: ' + old[:80])
    h = h.replace(old, new) if count == 0 else h.replace(old, new, count)

# prices (ironing 15.000đ)
must("price:20000, mode:'piece'", "price:15000, mode:'piece'")
# languages
must("if (['vi', 'en', 'ko', 'ru'].includes(lang)) return lang;", "if (" + LANGS + ".includes(lang)) return lang;")
must("let currentLang = detectLangFromUrl();", "let currentLang = (window.__blLang && " + LANGS + ".includes(window.__blLang)) ? window.__blLang : detectLangFromUrl();")
must("return UI_TEXT[key] ? UI_TEXT[key][currentLang] : key;", "return UI_TEXT[key] ? (UI_TEXT[key][currentLang] ?? UI_TEXT[key].en) : key;")
must("if (UI_TEXT[key]) el.innerHTML = UI_TEXT[key][currentLang];", "if (UI_TEXT[key]) el.innerHTML = UI_TEXT[key][currentLang] ?? UI_TEXT[key].en;")
must("if (UI_TEXT[key]) el.placeholder = UI_TEXT[key][currentLang];", "if (UI_TEXT[key]) el.placeholder = UI_TEXT[key][currentLang] ?? UI_TEXT[key].en;")
must("return s[key];\n  }", "return s[key] ?? s[field + 'En'];\n  }")
must("currentLang === 'ru' ? 'минимум ' : 'minimum ') + s.minQty + ' kg';",
     "currentLang === 'ru' ? 'минимум ' : currentLang === 'zh' ? '最少 ' : currentLang === 'ja' ? '最低 ' : 'minimum ') + s.minQty + ' kg';")
must("ru: ' (khách dùng bản RU)' };", "ru: ' (khách dùng bản RU)', zh: ' (khách dùng bản TRUNG)', ja: ' (khách dùng bản NHẬT)' };")
# inject extra translations right after UI_TEXT / SERVICES
must("  function t(key){", "  (function(){var X=" + json.dumps({k: {'zh': v[0], 'ja': v[1]} for k, v in ZH_JA.items()}, ensure_ascii=False) +
     ";for(var k in X){if(UI_TEXT[k])Object.assign(UI_TEXT[k],X[k]);}var S=" + json.dumps(SVC, ensure_ascii=False) +
     ";SERVICES.forEach(function(s){if(S[s.id])Object.assign(s,S[s.id]);});})();\n\n  function t(key){")
must("unitNoteMinPrefix: { vi: 'tối thiểu 1 ', en: 'minimum 1 ', ko: '최소 1', ru: 'минимум 1 ' },", "unitNoteMinPrefix: { vi: 'tối thiểu ', en: 'minimum ', ko: '최소 ', ru: 'минимум ' },")
# fonts: the site already loads Inter; drop the extra Google Fonts import (Fraunces) for speed
h = re.sub(r"@import url\('https://fonts\.googleapis\.com[^']*'\);", "", h)
open(dst, 'w', encoding='utf-8').write(h)
print('ok', len(h))
