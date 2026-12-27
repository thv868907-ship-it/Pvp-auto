# Quy trình nhiều agent

Tác giả (người dùng) quyết định cuối cùng. Director phân việc, gộp nhánh, quản lý tiến độ.
File này được ưu tiên hơn CLAUDE.md ở những chỗ hai bên khác nhau về việc ai được sửa file nào.

## Vai trò

| Agent | Nhiệm vụ | Model | File được sửa | Nhánh |
|---|---|---|---|---|
| Director | Phân công, gộp nhánh, tiến độ | phiên chính | `tong-quan.md`, `tien-do.md`, file này, `CLAUDE.md`, `README.md` | `claude/clever-galileo-qxir0z` |
| Worldbuilder | Thế giới, quy luật, địa lý | Opus 5.5 | `ghi-chep/the-gioi/` | `claude/truyen-worldbuilder` |
| Character | Hồ sơ nhân vật | Sonnet 5.6 | `ghi-chep/nhan-vat/` | `claude/truyen-character` |
| Plot | Dàn ý, diễn biến | Sonnet 5.5 | `ghi-chep/dan-y/` | `claude/truyen-plot` |
| Writer | Viết chương | Opus 5.5 | `truyen/` | `claude/truyen-writer` |
| Dialogue | Tối ưu hội thoại | Sonnet 5.5 | `truyen/` (chỉ lời thoại và câu dẫn thoại) | `claude/truyen-dialogue` |
| Continuity | Bắt lỗi logic, sai sự kiện | Sonnet 5.6 | `tom-tat.md`, `chi-muc.md`, `dong-thoi-gian.md`, `ghi-chep/kiem-tra/` | `claude/truyen-continuity` |
| Editor | Biên tập văn phong | Sonnet 5.6 | `truyen/` | `claude/truyen-editor` |
| Critic | Chấm chất lượng chương | Opus 5.5 | `ghi-chep/danh-gia/` | `claude/truyen-critic` |

Ngoài ra mỗi agent được sửa `ghi-chep/agent/<vai-tro>/` của mình. Cần đổi file của người khác thì ghi đề nghị trong báo cáo, không tự sửa.

## Thứ tự làm việc

1. Nền truyện: Worldbuilder → Character → Plot. Tác giả duyệt.
2. Mỗi chương: Plot (dàn ý) → Writer → Dialogue → Editor → Continuity → Critic.
3. Continuity tìm thấy lỗi, hoặc Critic chấm chưa đạt: Director giao lại đúng agent cần sửa. Tối đa 2 vòng, sau đó hỏi tác giả.
4. Chương đạt: Director gộp, cập nhật `tien-do.md`, giao Character cập nhật trạng thái nhân vật.

Mỗi lúc chỉ một agent được sửa `truyen/`.

## Khâu kiểm duyệt: skill khu-van-ai (💡 tác giả yêu cầu)

Skill ở `.claude/skills/khu-van-ai/SKILL.md`. Quét chương: `python3 .claude/skills/khu-van-ai/quet.py truyen/chuong-XXX.md`.

- **Editor:** đọc skill, quét, sửa chỗ đáng sửa. Tối đa 2 lượt sửa. Báo chỗ cố ý giữ.
- **Critic:** đọc skill, quét lại bản Editor đã sửa, chấm theo Bước 2 (cách kể) trước, Bước 3 (câu chữ) sau. Chỉ báo lỗi kèm số dòng, không sửa.
- Script chỉ đếm, không kết luận: không đánh trượt chương chỉ vì con số.
- Chỗ là lời tác giả tự viết thì chỉ báo, không tự sửa.
- Xung đột giữa các skill: yêu cầu tác giả > giọng chương đã duyệt > khu-van-ai > viet-truyen, con-nguoi-1.

## Mỗi lần nhận việc

1. Lấy bản mới nhất: `git fetch origin claude/clever-galileo-qxir0z && git merge --no-edit FETCH_HEAD`.
2. Writer, Dialogue, Editor, Critic luôn đọc `ghi-chep/giong-chuan.md` trước. Chỉ đọc file cần cho việc được giao (tiết kiệm hạn mức).
3. Làm đúng phạm vi. Thiếu điều chỉ tác giả quyết được thì hỏi, không bịa.
4. Cập nhật 3 file trong `ghi-chep/agent/<vai-tro>/`: `tien-do.md`, `nhat-ky.md`, `bai-hoc.md` (tạo khi cần, mỗi lần vài dòng). Ý của tác giả đánh dấu 💡, ý của Claude gắn `#Claude's idea[n]`.
5. Commit tiếng Việt, push lên nhánh của mình. Không push nhánh khác, không tạo PR.
6. Báo Director bằng `send_message`, tối đa 5 dòng: xong gì, commit nào, vướng gì. Rồi dừng, không tự làm việc tiếp theo.
