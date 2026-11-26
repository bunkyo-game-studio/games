#!/usr/bin/env python3
"""games.json を確かめる。  python3 scripts/check.py
JSON として読めるか、必要な項目があるか、リンクが https か、バナー画像があって大きさが合っているかを見ます。"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors, warns = [], []
try:
    data = json.load(open(os.path.join(ROOT, 'games.json'), encoding='utf-8'))
except Exception as e:
    print('games.json が JSON として読めません:', e); sys.exit(1)
games = data.get('games')
if not isinstance(games, list) or not games:
    print('"games" の一覧がありません'); sys.exit(1)
seen = set()
for i, g in enumerate(games, 1):
    gid = g.get('id', '')
    where = f'{i}件目（{gid or "id なし"}）'
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,39}', gid or ''): errors.append(f'{where}: id は半角の小文字・数字・ハイフンで')
    if gid in seen: errors.append(f'{where}: id が重複しています')
    seen.add(gid)
    for k in ('title', 'banner'):
        if not g.get(k): errors.append(f'{where}: {k} がありません')
    if len(g.get('title', '')) > 40: warns.append(f'{where}: title が長すぎます（40字まで表示）')
    if len(g.get('text', '')) > 30: warns.append(f'{where}: text が長め（結果画面では1行に切られます）')
    if not any(g.get(k) for k in ('ios', 'android', 'web')): errors.append(f'{where}: ios / android / web のどれかのリンクが必要です')
    for k in ('ios', 'android', 'web'):
        u = g.get(k)
        if u and not u.startswith('https://'): errors.append(f'{where}: {k} のリンクは https:// で始めてください')
    if g.get('ios') and not g['ios'].startswith('https://apps.apple.com/'): warns.append(f'{where}: ios は App Store のリンクにしてください')
    if g.get('android') and not g['android'].startswith('https://play.google.com/'): warns.append(f'{where}: android は Google Play のリンクにしてください')
    b = g.get('banner', '')
    if b and not b.startswith('https://'):
        path = os.path.join(ROOT, b)
        if not os.path.exists(path): errors.append(f'{where}: バナー {b} がありません')
        else:
            try:
                from PIL import Image
                w, h = Image.open(path).size
                if abs(w / h - 1200 / 630) > 0.03: warns.append(f'{where}: バナーの縦横比が 1.9:1 ではありません（{w}×{h}）')
            except ImportError:
                pass
            if os.path.getsize(path) > 200 * 1024: warns.append(f'{where}: バナーが 200KB を超えています')
for w in warns: print('注意:', w)
for e in errors: print('エラー:', e)
print(f'{len(games)} 件', 'OK' if not errors else 'エラーあり')
sys.exit(1 if errors else 0)
