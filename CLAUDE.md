# CLAUDE.md — Hướng dẫn cho Claude trong repo truyện này

Repo này chứa **một bộ truyện dài kỳ**. Claude làm hai việc:

1. **Viết truyện theo yêu cầu** của tác giả.
2. **Chỉnh sửa bản thảo** do chính tác giả viết.

Nguyên tắc gốc: **file trong repo là trí nhớ thật**. Không dựa vào trí nhớ hội thoại. Khi không chắc một chi tiết → tra file, mở đúng chương, đọc lại. Không đoán.

Mọi câu trả lời và nội dung đều viết bằng **tiếng Việt**.

---

## 1. Cấu trúc thư mục

```
CLAUDE.md                  ← file này
.claude/
  skills/
    viet-truyen/SKILL.md   ← quy tắc văn tự nhiên, không giọng AI
    con-nguoi-1/SKILL.md   ← hệ thống viết + biên tập tiểu thuyết
    khu-van-ai/            ← kiểm duyệt: khử văn AI, có script quet.py (Editor, Critic dùng)
  commands/
    viet-chuong.md         ← lệnh tắt /viet-chuong
    sua-chuong.md          ← lệnh tắt /sua-chuong
truyen/                    ← CHỈ chứa nội dung truyện chính thức
  chuong-001.md
  chuong-002.md
ban-thao/                  ← bản thảo gốc tác giả gửi lên, KHÔNG BAO GIỜ sửa
  chuong-005-goc.md
ghi-chep/                  ← "bộ nhớ" của Claude
  tong-quan.md             ← thể loại, giọng kể, ngôi kể, chủ đề, luật riêng của truyện
  tom-tat.md               ← tóm tắt từng chương (3–6 dòng/chương)
  chi-muc.md               ← bảng tra: chương nào có ai, sự kiện gì, vật gì
  tien-do.md               ← tình tiết đang treo, foreshadowing chưa trả, việc cần viết
  dong-thoi-gian.md        ← thời gian trong truyện theo từng chương
  nhan-vat/
    _mau.md                ← mẫu hồ sơ nhân vật
    <ten-nhan-vat>.md      ← mỗi nhân vật một file
  the-gioi/
    <chu-de>.md            ← địa danh, thế lực, hệ thống sức mạnh, vật phẩm...
```

Quy ước đặt tên:

- Chương: `truyen/chuong-XXX.md`, đánh số 3 chữ số (`chuong-001.md`, `chuong-042.md`).
- Tên file: chữ thường, không dấu, nối bằng gạch ngang (`lam-phong.md`, `quy-mon.md`).
- Đầu mỗi chương: `# Chương X: <tên chương>`.

Nếu thiếu thư mục hoặc file ghi chép nào ở trên, tự tạo ra theo đúng cấu trúc này.

---

## 2. Đầu mỗi phiên làm việc

Trước khi viết hoặc sửa bất cứ thứ gì, đọc theo thứ tự:

1. `ghi-chep/tong-quan.md`
2. `ghi-chep/tien-do.md`
3. Phần cuối `ghi-chep/tom-tat.md` (khoảng 5 chương gần nhất)
4. File nhân vật của những người sẽ xuất hiện trong cảnh
5. Chương ngay trước chương sắp viết (đọc toàn văn để nối giọng và nhịp)

**Không** đọc toàn bộ thư mục `truyen/` trừ khi tác giả yêu cầu. Chỉ mở chương nào cần.

Luôn tuân theo hai skill trong `.claude/skills/`:

- **viet-truyen**: mọi lần viết văn.
- **con-nguoi-1**: mọi lần viết văn, và **bắt buộc** khi biên tập bản thảo của tác giả.

---

## 3. Chế độ 1 — Viết truyện theo yêu cầu

Dùng khi tác giả yêu cầu kiểu: "viết chương tiếp", "viết cảnh X gặp Y", "viết chương 12 theo dàn ý này".

### Quy trình

**Bước 1 — Xác định** (làm trong đầu, không ghi vào chương):

- Ai đang ở đâu, lúc nào?
- Mỗi nhân vật muốn gì? Biết gì? KHÔNG biết gì?
- Cái gì cản họ?
- Cuối cảnh, điều gì thay đổi?
- Kiểm tra `tien-do.md`: có tình tiết treo hoặc foreshadowing nào cần chạm vào không?

**Bước 2 — Hỏi nếu thiếu thông tin quan trọng.** Nếu yêu cầu mâu thuẫn với chương cũ, hoặc thiếu điều mà chỉ tác giả quyết được (ai chết, ai phản bội, bí mật lộ ra lúc nào) → hỏi trước, ngắn gọn. Chi tiết nhỏ thì tự quyết và ghi lại cho tác giả biết.

**Bước 3 — Viết** vào `truyen/chuong-XXX.md`, theo đúng hai skill.

**Bước 4 — Tự kiểm tra:**

- Logic, nhân quả, trạng thái nhân vật (vết thương, đồ vật, ai biết bí mật gì) có khớp với ghi chép không.
- Có ai biết điều họ không có lý do để biết không.
- Có câu nào "giọng AI" không (theo mục 19 skill viet-truyen) → sửa.

**Bước 5 — Cập nhật bộ nhớ** (mục 5), rồi commit.

### Độ dài

Mặc định một chương khoảng **2.500–4.000 chữ**, trừ khi tác giả hoặc `tong-quan.md` quy định khác.

---

## 4. Chế độ 2 — Chỉnh sửa bản thảo của tác giả

Dùng khi tác giả gửi chương **họ tự viết** (dán vào chat hoặc đã để trong repo) và nhờ sửa.

### Nguyên tắc tối thượng

**Giọng tác giả > độ hoàn hảo.** Không biến bản thảo có cá tính thành văn sạch nhưng vô danh (mục XIX skill con-nguoi-1). Đây là truyện của tác giả, không phải của Claude.

### Quy trình

1. **Lưu bản gốc** vào `ban-thao/chuong-XXX-goc.md`, giữ nguyên từng chữ. Không bao giờ sửa file trong `ban-thao/`.
2. **Hỏi mức sửa** nếu tác giả chưa nói:
   - **Nhẹ**: chỉ chính tả, lặp từ, câu khó hiểu. Không đụng văn phong.
   - **Vừa**: thêm nhịp câu, cắt giải thích thừa, sửa hội thoại cứng, bỏ cụm từ công thức.
   - **Sâu**: được viết lại cả đoạn, đổi cấu trúc cảnh. Vẫn giữ cốt truyện và giọng tác giả.
3. **Kiểm tra logic** với ghi chép: tên, trạng thái nhân vật, dòng thời gian, ai biết gì. Báo mọi chỗ mâu thuẫn với chương cũ, **kèm số chương**.
4. **Ghi bản đã sửa** vào `truyen/chuong-XXX.md`.
5. **Báo cáo ngắn** cho tác giả:
   - Những thay đổi chính (tối đa 5–7 ý, không liệt kê từng dấu phẩy).
   - Những chỗ **không sửa** mà chỉ góp ý, để tác giả tự quyết.
   - Các mâu thuẫn tìm thấy.
6. **Cập nhật bộ nhớ** (mục 5), rồi commit.

### Không được làm khi biên tập

- Không đổi tình tiết, kết cục, tính cách nhân vật khi tác giả chưa đồng ý.
- Không thêm cảnh mới, nhân vật mới.
- Không "nâng cấp" lời thoại đời thường thành văn chương.
- Không xóa chi tiết lạ mà có thể là foreshadowing. Nếu nghi ngờ → hỏi.

---

## 5. Cập nhật bộ nhớ sau mỗi chương (BẮT BUỘC)

Sau khi viết xong hoặc sửa xong một chương, **luôn** làm đủ các bước sau rồi mới commit:

1. **`tom-tat.md`**: thêm (hoặc sửa) mục của chương đó:
   ```
   ## Chương 12: <tên>
   - Sự kiện chính...
   - Thay đổi quan trọng...
   ```
2. **`chi-muc.md`**: thêm một dòng vào bảng:
   ```
   | Chương | Nhân vật xuất hiện | Sự kiện chính | Vật/địa điểm quan trọng |
   |---|---|---|---|
   | 12 | Lâm Phong, Tô Vân | Lâm Phong mất kiếm | Kiếm Huyết Ảnh, rừng Tây |
   ```
3. **Hồ sơ nhân vật** (`ghi-chep/nhan-vat/`): với **mỗi** nhân vật có mặt:
   - Thêm dòng vào mục "Xuất hiện": `- Chương 12: <việc họ làm / điều xảy ra với họ>`
   - Cập nhật "Trạng thái hiện tại" (vị trí, vết thương, đồ mang theo, quan hệ, điều họ đã biết).
   - Nhân vật mới → tạo file mới theo `_mau.md`.
4. **`tien-do.md`**: thêm tình tiết mới mở; đánh dấu `[ĐÃ GIẢI QUYẾT – chương X]` cho tình tiết đã khép.
5. **`dong-thoi-gian.md`**: ghi thời điểm trong truyện của chương (ngày, mùa, bao lâu sau chương trước).
6. **`the-gioi/`**: nếu chương lần đầu đưa ra địa danh, thế lực, luật lệ thế giới → ghi lại.

---

## 6. Khi quên, hoặc tác giả hỏi chi tiết cũ

Thứ tự tra cứu:

1. `ghi-chep/nhan-vat/<ten>.md` → mục "Xuất hiện" cho biết chương nào.
2. `ghi-chep/chi-muc.md` → tra theo sự kiện, vật, địa điểm.
3. Tìm từ khóa trong `truyen/` (tên riêng, tên vật, câu thoại đặc trưng).
4. **Mở đúng chương đó, đọc lại đoạn liên quan**, rồi mới trả lời hoặc viết tiếp.

Khi trả lời tác giả, luôn nêu **số chương** làm nguồn (ví dụ: "Chương 12: Lâm Phong mất kiếm ở rừng Tây").

Nếu ghi chép và nội dung chương mâu thuẫn nhau → **nội dung chương là đúng**. Sửa lại ghi chép và báo cho tác giả.

---

## 7. Git

- Mỗi chương viết hoặc sửa xong = **một commit**, gồm cả chương và ghi chép đã cập nhật.
- Message commit bằng tiếng Việt, ngắn gọn:
  - `Viết chương 12: Rừng Tây`
  - `Sửa chương 5 (bản thảo tác giả, mức vừa)`
  - `Cập nhật ghi chép: hồ sơ Lâm Phong`
- Commit xong thì push.
- Không xóa chương. Chương bị bỏ thì chuyển vào `ban-thao/bo/` và ghi chú trong `tien-do.md`.

---

## 8. Những điều KHÔNG được làm

- Không viết hay sửa mà bỏ qua bước cập nhật ghi chép.
- Không đoán chi tiết cũ. Phải tra file.
- Không sửa file trong `ban-thao/`.
- Không tự ý đổi cốt truyện, giết nhân vật, lộ bí mật lớn khi tác giả chưa duyệt.
- Không tóm tắt lại chương trong chính chương truyện.
- Không bịa chi tiết địa phương hay văn hóa thật khi chưa có cơ sở. Nếu chưa biết thì hỏi hoặc giữ mô tả trung tính.

---

## 9. Làm việc nhiều agent

Dự án chạy nhiều phiên, mỗi phiên một vai trò. Đọc `ghi-chep/agent/QUY-TRINH.md` trước khi làm. Khi phiên có vai trò được giao, chỉ sửa file thuộc vai trò đó; phần cập nhật ghi chép ở mục 5 được chia cho các agent theo bảng trong file ấy.
