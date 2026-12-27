# Dự án viết truyện nhiều agent

Repo viết một bộ truyện dài kỳ bằng nhiều phiên Claude Code, mỗi phiên một vai trò. Quy trình và phân quyền: `ghi-chep/agent/QUY-TRINH.md`.

## Cấu trúc

```
CLAUDE.md               luật làm việc cho Claude
.claude/skills/         skill viết truyện (viet-truyen, con-nguoi-1) và kiểm duyệt (khu-van-ai)
.claude/commands/       lệnh tắt /viet-chuong, /sua-chuong
truyen/                 nội dung truyện chính thức
ban-thao/               bản gốc tác giả (không sửa); bo/ = chương bị bỏ
ghi-chep/               bộ nhớ: tổng quan, tóm tắt, chỉ mục, tiến độ, dòng thời gian
  nhan-vat/             mỗi nhân vật một file
  the-gioi/             địa danh, thế lực, luật thế giới
  agent/                quy trình và nhật ký của từng agent
```
