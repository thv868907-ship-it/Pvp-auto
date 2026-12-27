import re, sys, unicodedata, statistics as st
t = unicodedata.normalize("NFC", open(sys.argv[1], encoding="utf-8").read())
n = max(len(t.split()), 1)
# (tên, mẫu, ngưỡng gợi ý mỗi 1000 chữ)
R = [
 ("không phải/chỉ A mà B", r"(không|chẳng|chả) (phải|chỉ|còn)\b[^.!?\n]{1,80}?(\bmà\b|[.,;] ?(chỉ )?là\b)", 1),
 ("mơ hồ 'gì đó'", r"(điều|thứ|cái) gì đó|khó (tả|gọi tên|diễn tả)|không (thể )?gọi (được )?tên", 1),
 ("rào đón", r"dường như|có lẽ|như thể|tựa hồ|phảng phất", 3),
 ("so sánh", r"\b(như|tựa) (một|những|thể|muốn)\b|giống như", 3),
 ("cơ thể mòn", r"tim (\w+ )?(đập|thắt|lỡ)|sống lưng|nuốt (khan|nước bọt)|siết chặt|nắm chặt|trắng bệch|hít (một hơi )?(thật )?sâu|nín thở|khóe (môi|miệng)|lóe lên|đồng tử|cổ họng|lồng ngực|run rẩy", 2),
 ("không khí mòn", r"đặc quánh|bao trùm|ngừng (lại|trôi)|nuốt chửng|vàng vọt|im lìm|tĩnh lặng|lơ lửng", 1),
 ("giọng mòn", r"thì thầm|khàn đặc|khàn khàn|trầm thấp|không chút cảm xúc", 1),
 ("báo trước", r"không hề (hay )?biết|(đâu|không) ngờ rằng|chỉ mới bắt đầu|khoảnh khắc (đó|ấy|này)", 0.5),
 ("văn dịch", r"một cách \w+|điều (này|đó) (khiến|cho)|sự \w+ của", 1),
 ("gạch ngang giữa câu", r"(?<=\S) ?[—–] ?(?=\S)", 1),
]
print(f"{n} chữ")
for ten, mau, nguong in R:
    m = list(re.finditer(mau, t, re.I))
    k = len(m) * 1000 / n
    if not m: continue
    print(f"\n{'!!' if len(m) > 1 and k > nguong else '  '} {ten}: {len(m)} lần ({k:.1f}/1000)")
    for x in m[:12]:
        d = t.count("\n", 0, x.start()) + 1
        print(f"   dòng {d}: ...{t[max(0,x.start()-25):x.end()+25]!r}")
s = [len(x.split()) for x in re.split(r"[.!?…]+[\"”’]?\s+|\n+", t) if x.split()]
if len(s) > 5:
    print(f"\nĐộ dài câu: trung bình {st.mean(s):.1f}, lệch chuẩn {st.pstdev(s):.1f} (lệch dưới nửa trung bình là quá đều)")
doan = [p for p in t.split("\n") if p.strip()]
ke = [p for p in doan if not re.match(r"\s*[\"“\-–—]", p)]
cut = [p for p in ke if len(p.split()) <= 5]
if ke: print(f"Đoạn kể từ 5 chữ trở xuống: {len(cut)}/{len(ke)} (quá 1/6 là văn vụn)")
