# Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Kho độc lập:** `vbc-official/mfg-work-instruction-visual-sop` | **Giấy phép:** MIT

Chuyển hóa các quy trình văn bản dài dòng thành Hướng dẫn công việc trực quan (One-Point Lesson / Visual SOP) ngắn gọn, dễ hiểu bằng hình ảnh thực tế, giúp công nhân mới nhanh chóng thao tác đúng chuẩn ngay tại vị trí đứng máy.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Công nhân tại xưởng ít đọc tài liệu chữ dài dòng, dẫn đến làm theo thói quen truyền miệng và sai sót khác nhau giữa các ca.
- Tỷ lệ biến động nhân sự (Turnover) cao, cần rút ngắn thời gian đào tạo công nhân mới vào chuyền (Onboarding).
- Cần chuẩn hóa thao tác lắp ráp, vận hành máy, cài đặt thông số và kiểm tra chất lượng ngay tại trạm làm việc.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mfg-work-instruction-visual-sop` để thực hiện: Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Phương pháp Đào tạo trong công việc TWI-JI (Training Within Industry - Job Instruction) chuẩn hóa thao tác cốt lõi (Major Steps - Key Points - Reasons).
- Nguyên tắc Quản lý trực quan (Visual Management) và Bài học một điểm (OPL - One Point Lesson) trong hệ thống Lean/TPM.
- Tiêu chuẩn ISO 9001:2015 điều khoản 7.5 (Kiểm soát thông tin dạng văn bản) và 8.5.1 (Thông tin sẵn có tại nơi sử dụng).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin trạm làm việc (Workstation)** | Tên công đoạn, mã máy, mã sản phẩm áp dụng, dụng cụ và bảo hộ lao động (PPE) bắt buộc. |
| **Trình tự thao tác chuẩn** | Các bước thực hiện tuần tự từ lúc nhận bán thành phẩm đến khi chuyển giao sang công đoạn tiếp theo. |
| **Thông số kỹ thuật và điểm lỗi hay gặp** | Lực siết, nhiệt độ, thời gian giữ, hình ảnh minh họa sản phẩm Đạt (OK) và Không đạt (NG). |
| **Hồ sơ đào tạo công nhân hiện tại** | Danh sách công nhân đứng máy, trình độ tay nghề và các điểm hay thao tác sai cần nhấn mạnh. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin trạm làm việc (Workstation)": "<Tên công đoạn, mã máy, mã sản phẩm áp dụng, dụng>",
  "Trình tự thao tác chuẩn": "<Các bước thực hiện tuần tự từ lúc nhận bán thành>",
  "Thông số kỹ thuật và điểm lỗi hay gặp": "<Lực siết, nhiệt độ, thời gian giữ, hình ảnh minh>",
  "Hồ sơ đào tạo công nhân hiện tại": "<Danh sách công nhân đứng máy, trình độ tay nghề >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Quan sát thực tế công nhân giỏi nhất để bóc tách thao tác chuẩn (TWI)
  - Đứng tại trạm làm việc quan sát thực tế (không ngồi bàn giấy viết), chia công việc thành các Bước chính (Major Steps - không quá 5-7 bước cho 1 trang).
  - Xác định Điểm then chốt (Key Points - bí quyết để làm đúng, an toàn, không lỗi) và Lý do (Reasons) tại sao phải làm như vậy.

### Bước 2: Chụp ảnh thực tế góc nhìn người thao tác (Operator's Eye View)
  - Chụp ảnh rõ nét ở góc nhìn của chính người công nhân đứng làm việc, nền gọn gàng, đủ ánh sáng.
  - Dùng mũi tên, vòng tròn đánh dấu màu sắc nổi bật (Xanh lá = Đúng/OK, Đỏ = Sai/NG, Vàng = Chú ý an toàn) để chỉ thẳng vào điểm cần lưu ý trên ảnh.

### Bước 3: Thiết kế bố cục Visual SOP chuẩn 1 trang (Single-Page Format)
  - Bố cục rõ ràng gồm: Tiêu đề & Mã tài liệu (trên cùng), Biểu tượng PPE/An toàn bắt buộc, Dụng cụ & Vật tư cần có, Các bước thao tác dạng bảng Ảnh + Chú thích ngắn (<= 10-15 chữ/bước), và Ảnh so sánh OK vs NG.
  - Sử dụng cỡ chữ lớn (tối thiểu 14-16pt khi in A3/A4) để công nhân đứng ở khoảng cách 1 mét vẫn đọc rõ.

### Bước 4: Thử nghiệm thực tế (Gemba Test) và phê duyệt ban hành
  - Đưa bản nháp Visual SOP cho một công nhân mới chưa biết việc đọc và làm thử; chỗ nào họ hỏi lại hoặc làm ngập ngừng thì sửa lại câu chữ/hình ảnh cho rõ hơn.
  - Ký phê duyệt, ghi mã hiệu/phiên bản, ép plastic (hoặc lồng khung mica) và treo cố định đúng tầm mắt tại trạm làm việc.

### Bước 5: Áp dụng đào tạo 4 bước TWI và cập nhật khi có cải tiến
  - Tổ trưởng dùng Visual SOP để hướng dẫn công nhân mới theo 4 bước TWI: Chuẩn bị -> Làm mẫu -> Cho làm thử -> Theo dõi kiểm tra.
  - Thu hồi ngay bản cũ khi có thay đổi kỹ thuật (ECN) hoặc cải tiến Kaizen để tránh tồn tại 2 phiên bản song song trên chuyền.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc 80/20 trực quan: Ít nhất 60-70% diện tích của Visual SOP phải là hình ảnh/sơ đồ minh họa, câu chữ chỉ dùng động từ ngắn gọn (Cầm, Đặt, Siết, Kiểm tra).
- Mỗi Visual SOP chỉ hướng dẫn cho 1 trạm/1 công đoạn cụ thể (tối đa 1-2 trang A4/A3), không gộp cả quy trình dài 10 trang vào một chỗ.
- Bắt buộc phải có cặp ảnh so sánh Đạt (OK) và Lỗi hay gặp (NG) ngay trên bảng hướng dẫn.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chép nguyên văn bản Word toàn chữ dày đặc rồi in nhỏ xíu treo lên tường, không ai thèm đọc.
- [!] Chụp ảnh mờ, tối hoặc chụp toàn cảnh xưởng quá rộng khiến công nhân không nhìn thấy chi tiết tay thao tác.
- [!] Treo SOP ở tủ hồ sơ của Quản đốc thay vì treo ngay tại vị trí mắt nhìn của công nhân đứng máy.

### Checklist đầu ra bắt buộc
- [ ] Mẫu chuẩn (Template) Visual SOP 1 trang và mẫu One-Point Lesson (OPL) thống nhất toàn nhà máy.
- [ ] Bộ Visual SOP hoàn chỉnh cho các công đoạn trọng yếu đã chụp ảnh thực tế, đánh dấu OK/NG và PPE.
- [ ] Phiếu kiểm tra xác nhận công nhân hiểu và thao tác đúng theo Visual SOP (Skill Matrix / Training Record).
- [ ] Kế hoạch rà soát, thu hồi bản lỗi thời và cập nhật Visual SOP khi có thay đổi kỹ thuật (ECN).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mfg-work-instruction-visual-sop.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mfg-work-instruction-visual-sop` (Windows) hoặc `~/.gemini/config/plugins/mfg-work-instruction-visual-sop` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mfg-work-instruction-visual-sop/` vào `.agents/skills/mfg-work-instruction-visual-sop` hoặc `.claude/skills/mfg-work-instruction-visual-sop`.

### Cấu trúc tệp trong Repository
```text
mfg-work-instruction-visual-sop/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mfg-work-instruction-visual-sop/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
