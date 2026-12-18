#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="292"
SKILL_SLUG="mfg-work-instruction-visual-sop"
REPO_URL="https://github.com/vbc-official/mfg-work-instruction-visual-sop.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin trạm làm việc (Workstation)" "Tên công đoạn, mã máy, mã sản phẩm áp dụng, dụng cụ và bảo hộ lao động (PPE) bắt buộc."
  printf '  - %s: %s\n' "Trình tự thao tác chuẩn" "Các bước thực hiện tuần tự từ lúc nhận bán thành phẩm đến khi chuyển giao sang công đoạn tiếp theo."
  printf '  - %s: %s\n' "Thông số kỹ thuật và điểm lỗi hay gặp" "Lực siết, nhiệt độ, thời gian giữ, hình ảnh minh họa sản phẩm Đạt (OK) và Không đạt (NG)."
  printf '  - %s: %s\n' "Hồ sơ đào tạo công nhân hiện tại" "Danh sách công nhân đứng máy, trình độ tay nghề và các điểm hay thao tác sai cần nhấn mạnh."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Mẫu chuẩn (Template) Visual SOP 1 trang và mẫu One-Point Lesson (OPL) thống nhất toàn nhà máy."
  printf '%s\n' "2. [ ] Bộ Visual SOP hoàn chỉnh cho các công đoạn trọng yếu đã chụp ảnh thực tế, đánh dấu OK/NG và PPE."
  printf '%s\n' "3. [ ] Phiếu kiểm tra xác nhận công nhân hiểu và thao tác đúng theo Visual SOP (Skill Matrix / Training Record)."
  printf '%s\n' "4. [ ] Kế hoạch rà soát, thu hồi bản lỗi thời và cập nhật Visual SOP khi có thay đổi kỹ thuật (ECN)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
