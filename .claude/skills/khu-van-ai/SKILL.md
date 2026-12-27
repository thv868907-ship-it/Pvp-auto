---
name: "khu-van-ai"
description: "Dùng khi viết, viết tiếp, sửa hoặc soát truyện tiếng Việt để tránh văn phong AI; có danh sách dấu hiệu, cách sửa và script quét chương."
---

# Khử văn AI trong truyện

Skill này lo một việc: truyện viết ra không mang dấu vết văn AI. Cốt truyện, nhân vật, giọng kể lấy từ repo truyện và yêu cầu của tác giả. Khi xung đột, thứ tự ưu tiên là: yêu cầu của tác giả, giọng các chương tác giả đã duyệt, rồi mới tới skill này.

## Ba điều phải nắm trước

1. **Lỗi nặng nhất nằm ở cách kể, không nằm ở từ.** Nghiên cứu StoryScope (Đại học Maryland và Google DeepMind, 2026, arXiv 2604.03136) nhận ra truyện AI với độ chính xác khoảng 93% (macro-F1) mà chỉ xét cách dựng truyện. Thay từ xong mà khung truyện vẫn thế thì vẫn lộ.
2. **Xét mật độ, đừng xét từng chữ.** Một câu "không phải... mà là..." chẳng sao. Năm câu trong một chương thì có. Người viết giỏi cũng dùng mọi thứ trong danh sách dưới đây.
3. **Cấm tật này dễ đẻ ra tật khác.** Cấm "không phải A mà là B" thì máy viết "chẳng phải A. Là B." Cấm "giọng thì thầm" thì máy bịa cụm lạ tai. Vì vậy khi sửa, quay lại hỏi *cảnh này cần nói điều gì*, rồi viết câu mới. Đừng tráo từ đồng nghĩa.

## Bước 1: Chuẩn bị trước khi viết

Đọc 1 đến 3 đoạn tác giả tự viết hoặc đã duyệt (mỗi đoạn vài trăm chữ). Ghi ra cho mình: câu dài hay ngắn, có đùa không, xưng hô, từ vùng miền, thoại nhiều hay ít. Chưa có mẫu nào thì xin tác giả một đoạn; tác giả không có thì chọn một giọng kể cụ thể và giữ nguyên.

Rồi trả lời, mỗi câu một dòng:

- Người kể là ai, có thái độ gì với chuyện đang kể (thương, giễu, chán, bênh ai)?
- Trong cảnh này nhân vật muốn gì, giấu gì, hiểu sai điều gì?
- Có việc gì xảy ra mà không do nhân vật chính quyết định?
- Chi tiết nào chỉ truyện này mới có? Loại bỏ ba chi tiết đầu tiên nghĩ ra nếu truyện nào cũng dùng được.
- Cảnh dừng ở việc gì? Phải là một việc, không phải một bài học.

## Bước 2: Tránh lỗi ở tầng kể chuyện

Số trong ngoặc là tỉ lệ truyện AI so với truyện người viết có đặc điểm đó, theo StoryScope.

| Truyện AI hay làm | Làm thế này |
|---|---|
| Người kể nói thẳng chủ đề, bài học (77% / 52%) | Xóa câu nói ý nghĩa. Nếu xóa xong cảnh mất nghĩa thì sửa cảnh, đừng viết lại câu đó |
| Cảm xúc chỉ hiện qua cơ thể: ngực thắt, cổ nghẹn, tay run (81% / 38%) | Xem mục "Cảm xúc" bên dưới |
| Gần như không gọi tên cảm xúc (8% / 29%) | Cứ viết "Tùng sợ", "bà giận" khi đó là cách gọn nhất |
| Thoại thành tranh luận triết lý (59% / 34%) | Cho họ nói về tiền, cơm, đường đi, việc đang dở |
| Mùi hương rải khắp nơi (82% / 57%) | Chỉ tả mùi khi nhân vật có lý do để ý tới nó |
| Nhân vật chính tự giải quyết mọi chuyện (69% / 46%) | Để may rủi, người khác, hoặc sự chậm trễ quyết định vài lần |
| Không có chuyện phụ (79% / 57%) | Người phụ có việc riêng, chạy tiếp cả khi nhân vật chính vắng mặt |
| Kết bằng thấu hiểu, chấp nhận (47% / 27%) | Kết bằng việc: mất gì, được gì, còn nợ ai |
| Nhân vật chính sạch về đạo đức (mơ hồ đạo đức: 38% / 59%) | Cho làm một việc sai thật, có người chịu hậu quả |
| Nhắc sách, bài hát chung chung (72% / 50%) | Gọi đúng tên, hoặc bỏ |

Thêm bốn lỗi độc giả hay bắt được:

- **Cảnh nào cũng tả kỹ như nhau.** Việc đi từ cửa ra bàn thì một câu là xong. Dồn chữ cho chỗ quan trọng.
- **Nhắc lại đặc điểm nhân vật như mới gặp.** Vết sẹo, mái tóc bạc tả một lần, sau đó để yên.
- **Người mới xuất hiện như tờ khai.** Đừng ghi tuổi, chiều cao, trang phục một lượt. Cho họ làm gì đó.
- **Ai cũng nói một giọng.** Che tên người nói, nếu không đoán được là ai thì viết lại thoại.

Riêng Claude hay kể đều đều, căng thẳng ít leo thang, thích kết êm và thêm vĩ thanh. Khi dàn ý cần cao trào thì để nó nổ thật.

### Cảm xúc

"Tả, đừng kể" áp dụng máy móc chính là thứ làm lộ văn AI. Có bốn cách, hãy đổi luân phiên:

1. Gọi thẳng tên: *Tùng sợ.*
2. Một việc làm có hậu quả: *Tùng khóa cửa, rồi xuống kiểm tra lại hai lần nữa.*
3. Lời nói lệch: *"Mày ăn cơm chưa?" Tùng hỏi, dù mới thấy nó ăn xong.*
4. Bỏ qua, để tình huống tự nói.

Phản ứng cơ thể: tối đa một lần mỗi cảnh, không xếp chồng, tránh ngực, tim, sống lưng, cổ họng.

## Bước 3: Tránh lỗi ở tầng câu chữ

**Kiểu câu**

- "Không phải A, mà là B" và mọi biến thể ("chẳng phải... chỉ là...", "không chỉ... mà còn..."). Đây là tật bị nhắc tới nhiều nhất cả ở Việt Nam, Trung Quốc lẫn phương Tây. Nói thẳng B. Chỉ giữ khi có người trong truyện thật sự đang tưởng là A.
- Bộ ba: ba tính từ, ba vế, ba câu cụt liền nhau. Chuyện có mấy thứ thì kể mấy thứ.
- Câu chốt kiểu châm ngôn ở cuối đoạn. Xóa, đọc lại, gần như luôn hay hơn.
- Đoạn một câu, câu một chữ dùng để gây kịch tính ("Im lặng." "Rồi hắn cười."). Mỗi cảnh nhiều nhất một lần. Văn vụn liên tục cũng lộ như văn trơn.
- Dấu gạch ngang dài giữa câu. Đổi thành dấu phẩy hoặc tách câu. Gạch đầu dòng thoại thì bình thường.
- So sánh dày. Tối đa khoảng một hình ảnh mỗi trang. Vẽ thử nó ra trong đầu, không vẽ được thì bỏ. Tránh kho có sẵn: dao cắt, mực, mạng nhện, sóng, lưỡi dao, thủy triều.
- "Một điều gì đó", "thứ gì đó khó gọi tên". Gọi tên nó ra, hoặc bỏ.
- Đoạn nào cũng dài bằng nhau, câu nào cũng cân. Để độ dài đi theo việc xảy ra.
- Rào đón liên tục: "dường như", "có lẽ", "như thể", "tựa hồ".
- Hỏi rồi tự trả lời: "Hắn muốn gì? Hắn không biết."

**Cụm mòn**

- Cơ thể: tim đập thình thịch, lạnh sống lưng, nuốt khan, siết chặt nắm tay, khớp ngón tay trắng bệch, hít một hơi thật sâu, thở ra mà không biết mình đã nín thở, khóe môi nhếch lên, ánh mắt lóe lên, đồng tử co rút.
- Không khí: không khí đặc quánh, im lặng bao trùm, thời gian như ngừng lại, bóng tối nuốt chửng, ánh đèn vàng vọt, bụi lơ lửng trong nắng.
- Giọng: giọng khàn đặc, thì thầm gần như không nghe thấy, giọng trầm thấp, giọng không chút cảm xúc.
- Báo trước: không hề hay biết, đâu ngờ rằng, mọi chuyện chỉ mới bắt đầu, kể từ khoảnh khắc đó.
- Văn dịch: "một cách + tính từ", "sự/việc/điều" chồng nhau, bị động gượng, "của" dày đặc, "điều này khiến".
- Tên người, địa danh bật ra đầu tiên. Đặt tên theo quê, tuổi, gia đình nhân vật; tra danh sách nhân vật trong repo để khỏi trùng.

Danh sách này sẽ cũ dần. Thấy cụm nào lặp lại từ chương này sang chương khác thì thêm vào.

**Thoại**

- Người Việt nói thiếu chủ ngữ, dùng "à, ừ, thì, mà, chứ, đấy, nhỉ", gọi nhau theo vai vế. Xưng hô đổi khi quan hệ đổi.
- Không kể cho nhau nghe chuyện cả hai đã biết.
- Không trả lời đúng trọng tâm từng câu một. Có người lảng, có người nghe nhầm, có người đang bận.
- "Nói", "hỏi" là đủ. Không kèm trạng từ và cử chỉ vào từng câu thoại.

### Ví dụ sửa

**Văn AI:**
> Khang đứng lặng trước cánh cửa. Không phải vì sợ, mà là vì một điều gì đó sâu hơn thế. Tim cậu đập thình thịch, cổ họng nghẹn lại. Căn nhà im lìm, lạnh lẽo, xa lạ. Có những nơi, một khi đã rời đi, ta không bao giờ thật sự trở về.

**Sửa:**
> Khang tìm chìa khóa ở túi trái, túi phải, rồi nhớ ra mẹ đã thay ổ từ hồi tháng Ba. Cậu gọi cửa. Người ra mở là một ông mặc áo ba lỗ, tay còn cầm đũa.
>
> "Tìm ai?"
>
> Cậu đọc tên mẹ. Ông ta bảo nhà này ông thuê được hai tháng rồi.

Bản sửa không thay từ. Nó thay cảm giác mơ hồ bằng một chuyện đang xảy ra. Đừng chép ví dụ này vào truyện.

## Bước 4: Quét và sửa

1. Lưu script dưới đây vào thư mục tạm, chạy với file chương. Script chỉ đếm và chỉ chỗ, không kết luận.
2. Xem từng dòng bị chỉ: đáng giữ thì giữ, còn lại viết lại theo Bước 2 và 3. Chỗ là lời tác giả tự viết thì chỉ báo, không tự sửa.
3. Đọc lại như độc giả, trả lời: đoạn cuối có giảng nghĩa không? Có đoạn nào bê sang truyện khác vẫn vừa không? Có gì làm mình bất ngờ không?
4. **Sửa tối đa hai lượt.** Mỗi lượt đánh bóng đều làm văn phẳng thêm. Vẫn dở thì viết lại cảnh từ đầu.

```python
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
```

Ngưỡng là mức gợi ý, chỉnh theo giọng tác giả.

## Khi báo lại cho tác giả

Nói ngắn: đã sửa chỗ nào, chỗ nào cố ý giữ, chỗ nào cần tác giả quyết. Đừng hứa truyện sẽ "qua" máy dò AI, vì các máy đó hay sai. Không cố tình viết sai chính tả hay làm văn lủng củng để giả làm người.