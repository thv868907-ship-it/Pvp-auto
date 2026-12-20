# Repo truyện mẫu

Đây là repo **mẫu** để viết truyện bằng Claude Code. Phần ví dụ dùng một truyện giả tên "Đèn Đồng", đã điền sẵn 2 chương để bạn thấy các file ghi chép trông thế nào.

Khi bắt đầu truyện thật:
1. Xóa nội dung trong `truyen/` và `ban-thao/`.
2. Xóa các file nhân vật ví dụ trong `ghi-chep/nhan-vat/` (giữ `_mau.md`).
3. Điền lại `ghi-chep/tong-quan.md` cho truyện của bạn.
4. Làm trống `tom-tat.md`, `chi-muc.md`, `tien-do.md`, `dong-thoi-gian.md` (giữ tiêu đề và hàng đầu bảng).

Hoặc nói với Claude Code: "Dọn phần ví dụ, giữ cấu trúc, bắt đầu truyện mới tên ...".

## Cấu trúc

```
CLAUDE.md               luật làm việc cho Claude
.claude/skills/         2 skill viết truyện
.claude/commands/       lệnh tắt /viet-chuong, /sua-chuong
truyen/                 nội dung truyện chính thức
ban-thao/               bản gốc tác giả (không sửa); bo/ = chương bị bỏ
ghi-chep/               bộ nhớ: tổng quan, tóm tắt, chỉ mục, tiến độ, dòng thời gian
  nhan-vat/             mỗi nhân vật một file
  the-gioi/             địa danh, thế lực, luật thế giới
```
