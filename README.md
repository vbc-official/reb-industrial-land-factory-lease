# Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-industrial-land-factory-lease` | **Giấy phép:** MIT

Thẩm định pháp lý, hạ tầng kỹ thuật và đàm phán hợp đồng thuê lại đất Khu công nghiệp (KCN) hoặc thuê nhà xưởng xây sẵn (RBF) cho nhà đầu tư sản xuất FDI và trong nước tuân thủ Luật Đất đai 2024.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi doanh nghiệp sản xuất tìm thuê đất KCN để tự xây dựng nhà máy hoặc thuê nhà xưởng xây sẵn (Ready-Built Factory).
- Khi cần kiểm tra điều kiện cấp Giấy chứng nhận quyền sử dụng đất (Sổ hồng KCN) và quyền thế chấp tài sản gắn liền với đất.
- Khi đàm phán các điều khoản trọng yếu: giá thuê, phí quản lý hạ tầng, thời hạn thuê, điều kiện bàn giao và thoát hợp đồng.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-industrial-land-factory-lease` để thực hiện: Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thẩm định và đàm phán thuê đất Khu công nghiệp và nhà xưởng xây sẵn."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Đất đai số 31/2024/QH15 (quy định về đất khu công nghiệp, cụm công nghiệp và quyền của người thuê lại đất trả tiền một lần vs hàng năm).
- Nghị định 35/2022/NĐ-CP quy định về quản lý khu công nghiệp và khu kinh tế.
- Luật Đầu tư 2020 và Luật Bảo vệ môi trường 2020 (ngành nghề được phép tiếp nhận vào KCN và đánh giá tác động môi trường).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Nhu cầu sản xuất của bên thuê** | Ngành nghề sản xuất (mã VSIC), diện tích đất/xưởng cần thuê, nhu cầu công suất điện (kVA), nước, xử lý nước thải và tải trọng sàn. |
| **Hồ sơ pháp lý của Chủ đầu tư KCN** | Quyết định thành lập KCN, GCN quyền sử dụng đất của KCN, hình thức trả tiền thuê đất của KCN với Nhà nước (một lần hay hàng năm). |
| **Dự thảo hợp đồng và bảng giá** | Thỏa thuận giữ đất (MOU), Hợp đồng thuê lại đất/thuê nhà xưởng, phí quản lý hạ tầng, giá điện/nước/xử lý nước thải. |
| **Kế hoạch xin giấy phép đầu tư (IRC/ERC)** | Dự kiến tiến độ xin cấp IRC, ĐTM/Giấy phép môi trường, GPXD và ngày khởi công dự kiến. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nhu cầu sản xuất của bên thuê": "<Ngành nghề sản xuất (mã VSIC), diện tích đất/xưở>",
  "Hồ sơ pháp lý của Chủ đầu tư KCN": "<Quyết định thành lập KCN, GCN quyền sử dụng đất >",
  "Dự thảo hợp đồng và bảng giá": "<Thỏa thuận giữ đất (MOU), Hợp đồng thuê lại đất/>",
  "Kế hoạch xin giấy phép đầu tư (IRC/ERC)": "<Dự kiến tiến độ xin cấp IRC, ĐTM/Giấy phép môi t>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra sự phù hợp ngành nghề và năng lực hạ tầng KCN
  - Xác minh ngành nghề dự kiến của nhà đầu tư có nằm trong danh mục ngành nghề được phép thu hút của KCN (theo ĐTM tổng thể của KCN) hay không.
  - Kiểm tra công suất trạm biến áp, áp lực nước, công suất trạm xử lý nước thải tập trung (và tiêu chuẩn đầu vào cột A/B) đáp ứng nhu cầu sản xuất.

### Bước 2: Thẩm định pháp lý đất KCN và quyền cấp Sổ hồng cho bên thuê
  - Kiểm tra KCN đã hoàn thành giải phóng mặt bằng và đã nộp tiền thuê đất một lần cho Nhà nước hay trả tiền hàng năm (vì điều này quyết định bên thuê có được trả tiền một lần và thế chấp quyền sử dụng đất thuê lại hay không).
  - Xác minh thời hạn sử dụng đất còn lại của KCN và cam kết thời hạn bàn giao GCN quyền sử dụng đất cho bên thuê lại.

### Bước 3: Đàm phán cấu trúc giá thuê, phí quản lý và điều khoản điều chỉnh giá
  - Đàm phán rõ lịch thanh toán tiền thuê đất (gắn với các mốc: ký MOU, có IRC, bàn giao mặt bằng sạch, nhận Sổ hồng).
  - Đặt trần (Cap) cho mức tăng phí quản lý hạ tầng hàng năm (ví dụ tối đa 5%/năm hoặc theo CPI) và tách bạch phí dịch vụ tiện ích.

### Bước 4: Thiết lập điều kiện tiên quyết (Conditions Precedent) và bảo vệ quyền thoát
  - Đưa điều khoản hoàn trả 100% tiền cọc/giữ chỗ nếu nhà đầu tư không được cơ quan nhà nước cấp Giấy chứng nhận đăng ký đầu tư (IRC) hoặc ĐTM dù đã nộp hồ sơ hợp lệ.
  - Với nhà xưởng xây sẵn (RBF): kiểm tra thời gian miễn tiền thuê để lắp đặt máy móc (Fit-out period), tải trọng sàn (tấn/m2), chiều cao thông thủy và nghiệm thu PCCC hiện hữu của xưởng.

### Bước 5: Rà soát điều khoản chuyển nhượng, cho thuê lại và hoàn trả mặt bằng
  - Đàm phán quyền được cho thuê lại nhà xưởng dư thừa hoặc chuyển nhượng hợp đồng thuê cho công ty liên kết.
  - Quy định rõ điều kiện hoàn trả mặt bằng khi hết hạn thuê (có phải tháo dỡ nhà xưởng hay chuyển giao lại không).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Theo Luật Đất đai 2024: Doanh nghiệp thuê lại đất trong KCN chỉ được thế chấp quyền sử dụng đất và chuyển nhượng quyền sử dụng đất gắn với tài sản trên đất khi trả tiền thuê đất một lần cho cả thời gian thuê (và KCN cũng thuộc diện trả tiền một lần).
- Mật độ xây dựng tối đa trong lô đất nhà máy KCN thường từ 60% đến 70% tùy quy hoạch chi tiết KCN và QCVN 01:2021/BXD.
- Tổng chi phí chiếm dụng thực tế = Tiền thuê đất/xưởng + Phí quản lý hạ tầng (USD/m2/năm) + Chi phí tiện ích (Điện, Nước, Xử lý nước thải).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ký hợp đồng thuê đất KCN trả tiền một lần nhưng không kiểm tra KCN thực chất đang thuê đất trả tiền hàng năm với Nhà nước, dẫn đến không thể ra Sổ hồng trả tiền một lần để vay ngân hàng.
- [!] Đặt cọc giữ đất khi chưa có điều khoản hoàn cọc nếu không xin được IRC/Giấy phép môi trường cho ngành nghề đặc thù (như xi mạ, dệt nhuộm, hóa chất).
- [!] Thuê nhà xưởng xây sẵn chưa có nghiệm thu PCCC hoàn chỉnh cho công năng sản xuất của mình, dẫn đến tốn chi phí lớn để cải tạo lại hệ thống PCCC.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo thẩm định pháp lý & hạ tầng Khu công nghiệp / Nhà xưởng xây sẵn.
- [ ] Bảng so sánh tổng chi phí thuê 5-10 năm (Total Occupancy Cost Model).
- [ ] Danh mục điều khoản cần đàm phán (Redline Term Sheet) cho MOU và Hợp đồng thuê lại đất/xưởng.
- [ ] Checklist thủ tục sau ký hợp đồng: IRC -> ERC -> ĐTM/GPMT -> GPXD -> Cấp Sổ hồng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-industrial-land-factory-lease.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-industrial-land-factory-lease` (Windows) hoặc `~/.gemini/config/plugins/reb-industrial-land-factory-lease` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-industrial-land-factory-lease/` vào `.agents/skills/reb-industrial-land-factory-lease` hoặc `.claude/skills/reb-industrial-land-factory-lease`.

### Cấu trúc tệp trong Repository
```text
reb-industrial-land-factory-lease/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-industrial-land-factory-lease/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
