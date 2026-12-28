# legal-vn (Vietnam Software Legal & Policy Compliance Skill)

> Skill chuẩn hóa quy trình rà soát pháp lý, kiểm tra tuân thủ kỹ thuật và soạn thảo bộ chính sách cho **mọi phần mềm, web app, SaaS, mobile app, sàn thương mại điện tử, nền tảng AI và cộng đồng số tại Việt Nam**.

Dựa trên kinh nghiệm thực chiến từ việc kiểm toán tuân thủ pháp luật Việt Nam trên codebase thật, bộ skill này giúp AI Coding Agent:
1. **Kiểm kê dữ liệu người dùng thực tế từ source code** (không suy đoán tính năng không có trong code).
2. **Đánh giá mô hình kinh doanh** (SaaS thu phí, sàn trung gian, bán hàng trực tiếp, cộng đồng/UGC, AI, điểm thưởng/ví nội bộ, thanh toán QR/cổng thanh toán).
3. **Đối chiếu khung pháp lý Việt Nam** (`Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15` & `NĐ 356/2025/NĐ-CP`, `Luật Thương mại điện tử 122/2025/QH15`, `Luật An ninh mạng 116/2025/QH15` & `NĐ 147/2024/NĐ-CP`, `Luật Công nghiệp công nghệ số 71/2025/QH15`, `Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15`).
4. **Kiểm tra lỗ hổng kỹ thuật liên quan trực tiếp đến pháp lý** (Consent gate trước khi đăng nhập, bảng lịch sử đồng ý `UserConsents`, xóa tài khoản có thời gian chờ & dọn FK an toàn, chống IDOR/SSRF/XSS).
5. **Sinh bộ tài liệu chính sách đồng bộ với code thực tế** bằng hệ thống template tham số hóa (`Terms of Service`, `Privacy Policy`, `Cookie Policy`, `Account Deletion Policy`, `Community Guidelines`, `Content/Product Submission Policy`).

---

## Cấu trúc Skill

```text
legal-vn/
├── SKILL.md                                         # Hướng dẫn thực thi 5 pha cho AI Agent
├── README.md                                        # Tài liệu giới thiệu & hướng dẫn cài đặt
├── references/
│   ├── VIETNAM_DIGITAL_LAWS_REFERENCE.md            # Ma trận luật số Việt Nam & nhóm phần mềm áp dụng
│   └── LEGAL_SECURITY_CHECKLIST.md                  # Checklist kỹ thuật (Consent, Deletion, SSRF, IDOR, XSS)
└── templates/
    ├── 01_SYSTEM_DATA_INVENTORY_TEMPLATE.md         # Mẫu kiểm kê dữ liệu từ source code
    ├── 02_BUSINESS_MODEL_ASSESSMENT_TEMPLATE.md     # Mẫu phân loại mô hình vận hành & rủi ro
    ├── TERMS_OF_SERVICE_TEMPLATE.md                 # Mẫu Điều khoản sử dụng (đa mô hình phần mềm)
    ├── PRIVACY_POLICY_TEMPLATE.md                   # Mẫu Chính sách bảo mật (theo Luật BVDLCN)
    ├── COOKIE_POLICY_TEMPLATE.md                    # Mẫu Chính sách Cookie & Storage
    ├── ACCOUNT_DELETION_POLICY_TEMPLATE.md          # Mẫu Chính sách xóa tài khoản & lưu giữ hợp pháp
    ├── COMMUNITY_GUIDELINES_TEMPLATE.md             # Mẫu Quy định cộng đồng / UGC
    ├── CONTENT_SUBMISSION_POLICY_TEMPLATE.md        # Mẫu Quy định đăng tải nội dung/sản phẩm/ứng dụng
    └── FINAL_LEGAL_POLICY_REPORT_TEMPLATE.md        # Mẫu báo cáo rà soát cuối cùng
```

---

## Cách cài đặt cho mọi AI Agent

### 1. Dùng cho từng dự án (Project-scoped)
Clone trực tiếp vào thư mục `.agents/skills/legal-vn` của dự án:

```bash
git clone https://github.com/phanngocductdmu/legal_vn.git .agents/skills/legal-vn
```

### 2. Dùng toàn cục trên máy (Global)
- **Antigravity**:
  ```bash
  git clone https://github.com/phanngocductdmu/legal_vn.git ~/.gemini/config/skills/legal-vn
  ```
- **Claude Code / OpenCode / Codex**:
  Clone vào thư mục skill tương ứng của công cụ (ví dụ `~/.claude/skills/legal-vn` hoặc `.agents/skills/legal-vn`).

---

## Cách gọi Skill khi làm việc

Sau khi cài đặt, bạn chỉ cần yêu cầu AI Agent bằng tiếng Việt hoặc tiếng Anh, ví dụ:
- *"Dùng skill `legal-vn` kiểm tra tuân thủ pháp lý Việt Nam cho dự án này và tạo bộ Privacy / Terms khớp với codebase."*
- *"Audit luồng đăng ký, xóa tài khoản, cookie và thanh toán của app theo `legal-vn`."*
- *"Soạn `TERMS_OF_SERVICE.md` và `PRIVACY_POLICY.md` cho phần mềm SaaS mới từ source code hiện tại."*

---

## Lưu ý quan trọng (Legal Disclaimer)

Bộ skill này là **công cụ kỹ thuật — kiểm toán quy trình phần mềm**, giúp đội ngũ kỹ sư rà soát code và lập dự thảo tài liệu pháp lý chính xác với thực tế vận hành hệ thống. Nội dung sinh ra **không cấu thành tư vấn pháp lý chính thức**. Trước khi công bố thương mại hoặc thực hiện thủ tục hành chính với cơ quan nhà nước (Bộ Công Thương, Bộ Công an...), chủ sở hữu cần bổ sung thông tin pháp nhân và nhờ **luật sư / chuyên gia pháp lý tại Việt Nam** thẩm định các mục gắn nhãn `NEEDS_LEGAL_REVIEW`.
