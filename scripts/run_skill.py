#!/usr/bin/env python3
"""Python runner and input validator for reb-industrial-land-factory-lease."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "346",
  "slug": "reb-industrial-land-factory-lease",
  "title": "Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn",
  "description": "Thẩm định pháp lý, hạ tầng kỹ thuật và đàm phán hợp đồng thuê lại đất Khu công nghiệp (KCN) hoặc thuê nhà xưởng xây sẵn (RBF) cho nhà đầu tư sản xuất FDI và trong nước tuân thủ Luật Đất đai 2024.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Nhu cầu sản xuất của bên thuê",
      "detail": "Ngành nghề sản xuất (mã VSIC), diện tích đất/xưởng cần thuê, nhu cầu công suất điện (kVA), nước, xử lý nước thải và tải trọng sàn."
    },
    {
      "field": "Hồ sơ pháp lý của Chủ đầu tư KCN",
      "detail": "Quyết định thành lập KCN, GCN quyền sử dụng đất của KCN, hình thức trả tiền thuê đất của KCN với Nhà nước (một lần hay hàng năm)."
    },
    {
      "field": "Dự thảo hợp đồng và bảng giá",
      "detail": "Thỏa thuận giữ đất (MOU), Hợp đồng thuê lại đất/thuê nhà xưởng, phí quản lý hạ tầng, giá điện/nước/xử lý nước thải."
    },
    {
      "field": "Kế hoạch xin giấy phép đầu tư (IRC/ERC)",
      "detail": "Dự kiến tiến độ xin cấp IRC, ĐTM/Giấy phép môi trường, GPXD và ngày khởi công dự kiến."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra sự phù hợp ngành nghề và năng lực hạ tầng KCN",
      "actions": [
        "Xác minh ngành nghề dự kiến của nhà đầu tư có nằm trong danh mục ngành nghề được phép thu hút của KCN (theo ĐTM tổng thể của KCN) hay không.",
        "Kiểm tra công suất trạm biến áp, áp lực nước, công suất trạm xử lý nước thải tập trung (và tiêu chuẩn đầu vào cột A/B) đáp ứng nhu cầu sản xuất."
      ]
    },
    {
      "stepTitle": "Thẩm định pháp lý đất KCN và quyền cấp Sổ hồng cho bên thuê",
      "actions": [
        "Kiểm tra KCN đã hoàn thành giải phóng mặt bằng và đã nộp tiền thuê đất một lần cho Nhà nước hay trả tiền hàng năm (vì điều này quyết định bên thuê có được trả tiền một lần và thế chấp quyền sử dụng đất thuê lại hay không).",
        "Xác minh thời hạn sử dụng đất còn lại của KCN và cam kết thời hạn bàn giao GCN quyền sử dụng đất cho bên thuê lại."
      ]
    },
    {
      "stepTitle": "Đàm phán cấu trúc giá thuê, phí quản lý và điều khoản điều chỉnh giá",
      "actions": [
        "Đàm phán rõ lịch thanh toán tiền thuê đất (gắn với các mốc: ký MOU, có IRC, bàn giao mặt bằng sạch, nhận Sổ hồng).",
        "Đặt trần (Cap) cho mức tăng phí quản lý hạ tầng hàng năm (ví dụ tối đa 5%/năm hoặc theo CPI) và tách bạch phí dịch vụ tiện ích."
      ]
    },
    {
      "stepTitle": "Thiết lập điều kiện tiên quyết (Conditions Precedent) và bảo vệ quyền thoát",
      "actions": [
        "Đưa điều khoản hoàn trả 100% tiền cọc/giữ chỗ nếu nhà đầu tư không được cơ quan nhà nước cấp Giấy chứng nhận đăng ký đầu tư (IRC) hoặc ĐTM dù đã nộp hồ sơ hợp lệ.",
        "Với nhà xưởng xây sẵn (RBF): kiểm tra thời gian miễn tiền thuê để lắp đặt máy móc (Fit-out period), tải trọng sàn (tấn/m2), chiều cao thông thủy và nghiệm thu PCCC hiện hữu của xưởng."
      ]
    },
    {
      "stepTitle": "Rà soát điều khoản chuyển nhượng, cho thuê lại và hoàn trả mặt bằng",
      "actions": [
        "Đàm phán quyền được cho thuê lại nhà xưởng dư thừa hoặc chuyển nhượng hợp đồng thuê cho công ty liên kết.",
        "Quy định rõ điều kiện hoàn trả mặt bằng khi hết hạn thuê (có phải tháo dỡ nhà xưởng hay chuyển giao lại không)."
      ]
    }
  ],
  "rules": [
    "Theo Luật Đất đai 2024: Doanh nghiệp thuê lại đất trong KCN chỉ được thế chấp quyền sử dụng đất và chuyển nhượng quyền sử dụng đất gắn với tài sản trên đất khi trả tiền thuê đất một lần cho cả thời gian thuê (và KCN cũng thuộc diện trả tiền một lần).",
    "Mật độ xây dựng tối đa trong lô đất nhà máy KCN thường từ 60% đến 70% tùy quy hoạch chi tiết KCN và QCVN 01:2021/BXD.",
    "Tổng chi phí chiếm dụng thực tế = Tiền thuê đất/xưởng + Phí quản lý hạ tầng (USD/m2/năm) + Chi phí tiện ích (Điện, Nước, Xử lý nước thải)."
  ],
  "pitfalls": [
    "Ký hợp đồng thuê đất KCN trả tiền một lần nhưng không kiểm tra KCN thực chất đang thuê đất trả tiền hàng năm với Nhà nước, dẫn đến không thể ra Sổ hồng trả tiền một lần để vay ngân hàng.",
    "Đặt cọc giữ đất khi chưa có điều khoản hoàn cọc nếu không xin được IRC/Giấy phép môi trường cho ngành nghề đặc thù (như xi mạ, dệt nhuộm, hóa chất).",
    "Thuê nhà xưởng xây sẵn chưa có nghiệm thu PCCC hoàn chỉnh cho công năng sản xuất của mình, dẫn đến tốn chi phí lớn để cải tạo lại hệ thống PCCC."
  ],
  "checklist": [
    "Báo cáo thẩm định pháp lý & hạ tầng Khu công nghiệp / Nhà xưởng xây sẵn.",
    "Bảng so sánh tổng chi phí thuê 5-10 năm (Total Occupancy Cost Model).",
    "Danh mục điều khoản cần đàm phán (Redline Term Sheet) cho MOU và Hợp đồng thuê lại đất/xưởng.",
    "Checklist thủ tục sau ký hợp đồng: IRC -> ERC -> ĐTM/GPMT -> GPXD -> Cấp Sổ hồng."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
