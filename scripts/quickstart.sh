#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="346"
SKILL_SLUG="reb-industrial-land-factory-lease"
REPO_URL="https://github.com/vbc-official/reb-industrial-land-factory-lease.git"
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
  printf '  - %s: %s\n' "Nhu cầu sản xuất của bên thuê" "Ngành nghề sản xuất (mã VSIC), diện tích đất/xưởng cần thuê, nhu cầu công suất điện (kVA), nước, xử lý nước thải và tải trọng sàn."
  printf '  - %s: %s\n' "Hồ sơ pháp lý của Chủ đầu tư KCN" "Quyết định thành lập KCN, GCN quyền sử dụng đất của KCN, hình thức trả tiền thuê đất của KCN với Nhà nước (một lần hay hàng năm)."
  printf '  - %s: %s\n' "Dự thảo hợp đồng và bảng giá" "Thỏa thuận giữ đất (MOU), Hợp đồng thuê lại đất/thuê nhà xưởng, phí quản lý hạ tầng, giá điện/nước/xử lý nước thải."
  printf '  - %s: %s\n' "Kế hoạch xin giấy phép đầu tư (IRC/ERC)" "Dự kiến tiến độ xin cấp IRC, ĐTM/Giấy phép môi trường, GPXD và ngày khởi công dự kiến."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Báo cáo thẩm định pháp lý & hạ tầng Khu công nghiệp / Nhà xưởng xây sẵn."
  printf '%s\n' "2. [ ] Bảng so sánh tổng chi phí thuê 5-10 năm (Total Occupancy Cost Model)."
  printf '%s\n' "3. [ ] Danh mục điều khoản cần đàm phán (Redline Term Sheet) cho MOU và Hợp đồng thuê lại đất/xưởng."
  printf '%s\n' "4. [ ] Checklist thủ tục sau ký hợp đồng: IRC -> ERC -> ĐTM/GPMT -> GPXD -> Cấp Sổ hồng."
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
