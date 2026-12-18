#!/usr/bin/env python3
"""Python runner and input validator for mfg-work-instruction-visual-sop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
