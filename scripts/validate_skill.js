#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "292",
  "slug": "mfg-work-instruction-visual-sop",
  "title": "Biên soạn Hướng dẫn công việc trực quan (Visual SOP) tại chuyền sản xuất",
  "description": "Chuyển hóa các quy trình văn bản dài dòng thành Hướng dẫn công việc trực quan (One-Point Lesson / Visual SOP) ngắn gọn, dễ hiểu bằng hình ảnh thực tế, giúp công nhân mới nhanh chóng thao tác đúng chuẩn ngay tại vị trí đứng máy.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin trạm làm việc (Workstation)",
      "detail": "Tên công đoạn, mã máy, mã sản phẩm áp dụng, dụng cụ và bảo hộ lao động (PPE) bắt buộc."
    },
    {
      "field": "Trình tự thao tác chuẩn",
      "detail": "Các bước thực hiện tuần tự từ lúc nhận bán thành phẩm đến khi chuyển giao sang công đoạn tiếp theo."
    },
    {
      "field": "Thông số kỹ thuật và điểm lỗi hay gặp",
      "detail": "Lực siết, nhiệt độ, thời gian giữ, hình ảnh minh họa sản phẩm Đạt (OK) và Không đạt (NG)."
    },
    {
      "field": "Hồ sơ đào tạo công nhân hiện tại",
      "detail": "Danh sách công nhân đứng máy, trình độ tay nghề và các điểm hay thao tác sai cần nhấn mạnh."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Quan sát thực tế công nhân giỏi nhất để bóc tách thao tác chuẩn (TWI)",
      "actions": [
        "Đứng tại trạm làm việc quan sát thực tế (không ngồi bàn giấy viết), chia công việc thành các Bước chính (Major Steps - không quá 5-7 bước cho 1 trang).",
        "Xác định Điểm then chốt (Key Points - bí quyết để làm đúng, an toàn, không lỗi) và Lý do (Reasons) tại sao phải làm như vậy."
      ]
    },
    {
      "stepTitle": "Chụp ảnh thực tế góc nhìn người thao tác (Operator's Eye View)",
      "actions": [
        "Chụp ảnh rõ nét ở góc nhìn của chính người công nhân đứng làm việc, nền gọn gàng, đủ ánh sáng.",
        "Dùng mũi tên, vòng tròn đánh dấu màu sắc nổi bật (Xanh lá = Đúng/OK, Đỏ = Sai/NG, Vàng = Chú ý an toàn) để chỉ thẳng vào điểm cần lưu ý trên ảnh."
      ]
    },
    {
      "stepTitle": "Thiết kế bố cục Visual SOP chuẩn 1 trang (Single-Page Format)",
      "actions": [
        "Bố cục rõ ràng gồm: Tiêu đề & Mã tài liệu (trên cùng), Biểu tượng PPE/An toàn bắt buộc, Dụng cụ & Vật tư cần có, Các bước thao tác dạng bảng Ảnh + Chú thích ngắn (<= 10-15 chữ/bước), và Ảnh so sánh OK vs NG.",
        "Sử dụng cỡ chữ lớn (tối thiểu 14-16pt khi in A3/A4) để công nhân đứng ở khoảng cách 1 mét vẫn đọc rõ."
      ]
    },
    {
      "stepTitle": "Thử nghiệm thực tế (Gemba Test) và phê duyệt ban hành",
      "actions": [
        "Đưa bản nháp Visual SOP cho một công nhân mới chưa biết việc đọc và làm thử; chỗ nào họ hỏi lại hoặc làm ngập ngừng thì sửa lại câu chữ/hình ảnh cho rõ hơn.",
        "Ký phê duyệt, ghi mã hiệu/phiên bản, ép plastic (hoặc lồng khung mica) và treo cố định đúng tầm mắt tại trạm làm việc."
      ]
    },
    {
      "stepTitle": "Áp dụng đào tạo 4 bước TWI và cập nhật khi có cải tiến",
      "actions": [
        "Tổ trưởng dùng Visual SOP để hướng dẫn công nhân mới theo 4 bước TWI: Chuẩn bị -> Làm mẫu -> Cho làm thử -> Theo dõi kiểm tra.",
        "Thu hồi ngay bản cũ khi có thay đổi kỹ thuật (ECN) hoặc cải tiến Kaizen để tránh tồn tại 2 phiên bản song song trên chuyền."
      ]
    }
  ],
  "rules": [
    "Quy tắc 80/20 trực quan: Ít nhất 60-70% diện tích của Visual SOP phải là hình ảnh/sơ đồ minh họa, câu chữ chỉ dùng động từ ngắn gọn (Cầm, Đặt, Siết, Kiểm tra).",
    "Mỗi Visual SOP chỉ hướng dẫn cho 1 trạm/1 công đoạn cụ thể (tối đa 1-2 trang A4/A3), không gộp cả quy trình dài 10 trang vào một chỗ.",
    "Bắt buộc phải có cặp ảnh so sánh Đạt (OK) và Lỗi hay gặp (NG) ngay trên bảng hướng dẫn."
  ],
  "pitfalls": [
    "Chép nguyên văn bản Word toàn chữ dày đặc rồi in nhỏ xíu treo lên tường, không ai thèm đọc.",
    "Chụp ảnh mờ, tối hoặc chụp toàn cảnh xưởng quá rộng khiến công nhân không nhìn thấy chi tiết tay thao tác.",
    "Treo SOP ở tủ hồ sơ của Quản đốc thay vì treo ngay tại vị trí mắt nhìn của công nhân đứng máy."
  ],
  "checklist": [
    "Mẫu chuẩn (Template) Visual SOP 1 trang và mẫu One-Point Lesson (OPL) thống nhất toàn nhà máy.",
    "Bộ Visual SOP hoàn chỉnh cho các công đoạn trọng yếu đã chụp ảnh thực tế, đánh dấu OK/NG và PPE.",
    "Phiếu kiểm tra xác nhận công nhân hiểu và thao tác đúng theo Visual SOP (Skill Matrix / Training Record).",
    "Kế hoạch rà soát, thu hồi bản lỗi thời và cập nhật Visual SOP khi có thay đổi kỹ thuật (ECN)."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
