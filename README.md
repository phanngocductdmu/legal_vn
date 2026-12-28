# legal-vn (Vietnam Software Legal & Policy Compliance Skill)

[![Featured on Chợ Dev](https://chodev.pro/api/badges/legal-vn-agent-skill?theme=dark)](https://chodev.pro/p/legal-vn-agent-skill?utm_source=chodev_badge&utm_medium=website)

> Skill chuẩn hóa quy trình rà soát pháp lý, kiểm tra tuân thủ kỹ thuật và soạn thảo bộ chính sách cho **mọi phần mềm, web app, SaaS, mobile app, sàn thương mại điện tử, nền tảng AI và cộng đồng số tại Việt Nam**.

Dựa trên kinh nghiệm thực chiến kiểm toán tuân thủ pháp luật Việt Nam trên codebase thật, bộ skill này giúp AI Coding Agent:
1. **Kiểm kê dữ liệu người dùng thực tế từ source code** (không suy đoán tính năng không có trong code).
2. **Đánh giá mô hình kinh doanh** (SaaS B2B/B2C thu phí, sàn trung gian, bán hàng trực tiếp, mobile app, cộng đồng/UGC, AI, điểm thưởng/credit nội bộ, thanh toán).
3. **Đối chiếu khung pháp lý Việt Nam** (`Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15` & `NĐ 356/2025/NĐ-CP`, `Luật Thương mại điện tử 122/2025/QH15`, `Luật An ninh mạng 116/2025/QH15` & `NĐ 147/2024/NĐ-CP`, `Luật Công nghiệp công nghệ số 71/2025/QH15`, `Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15`).
4. **Kiểm tra lỗ hổng kỹ thuật liên quan trực tiếp đến pháp lý** (Consent gate trước đăng nhập, bảng lịch sử đồng ý `UserConsents`, xóa tài khoản có grace period & chuẩn App Store/Play Store, chống IDOR/SSRF/XSS).
5. **Sinh và tự động kiểm tra bộ tài liệu chính sách** bằng template tham số hóa + script `scripts/validate_legal_docs.py`.

---

## Cấu trúc Skill

```text
legal-vn/
├── SKILL.md                                         # Hướng dẫn thực thi 5 pha cho AI Agent
├── README.md                                        # Tài liệu giới thiệu & hướng dẫn cài đặt
├── LICENSE                                          # Giấy phép mã nguồn mở MIT
├── .gitattributes                                   # Chuẩn hóa LF cross-platform
├── scripts/
│   └── validate_legal_docs.py                       # Script kiểm tra placeholder/secret/tài liệu thiếu
├── references/
│   ├── VIETNAM_DIGITAL_LAWS_REFERENCE.md            # Ma trận luật số Việt Nam, Mobile Store & B2B DPA
│   └── LEGAL_SECURITY_CHECKLIST.md                  # Checklist kỹ thuật (Consent, Deletion, SSRF, IDOR, XSS)
└── templates/
    ├── 01_SYSTEM_DATA_INVENTORY_TEMPLATE.md         # Mẫu kiểm kê dữ liệu từ source code
    ├── 02_BUSINESS_MODEL_ASSESSMENT_TEMPLATE.md     # Mẫu phân loại mô hình vận hành & rủi ro
    ├── 03_LEGAL_RESEARCH_TEMPLATE.md                # Mẫu bảng nghiên cứu & đối chiếu văn bản pháp lý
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

### 1. Cài trực tiếp vào từng dự án (Project-scoped)
- **Antigravity / Codex / OpenCode / Cursor** (dùng thư mục `.agents/skills/`):
  ```bash
  git clone https://github.com/phanngocductdmu/legal_vn.git .agents/skills/legal-vn
  ```
- **Claude Code** (dùng thư mục `.claude/skills/`):
  ```bash
  git clone https://github.com/phanngocductdmu/legal_vn.git .claude/skills/legal-vn
  ```

> **Mẹo khi dự án đã có Git:** Nếu bạn muốn commit thư mục skill chung vào repo của team, hãy xóa thư mục `.git` bên trong folder vừa clone (ví dụ `rm -rf .agents/skills/legal-vn/.git`). Nếu muốn giữ riêng để `git pull` cập nhật độc lập, thêm `.agents/skills/legal-vn/` vào `.gitignore`.

### 2. Cài toàn cục 1 lần cho mọi dự án trên máy (Global)
- **Antigravity:**
  ```bash
  git clone https://github.com/phanngocductdmu/legal_vn.git ~/.gemini/config/skills/legal-vn
  ```
- **Claude Code:**
  ```bash
  git clone https://github.com/phanngocductdmu/legal_vn.git ~/.claude/skills/legal-vn
  ```

---

## Cách gọi Skill & Kiểm tra đầu ra

Sau khi cài đặt, bạn chỉ cần yêu cầu AI Agent bằng tiếng Việt hoặc tiếng Anh:
- *"Dùng skill `legal-vn` kiểm tra tuân thủ pháp lý Việt Nam cho dự án này và tạo bộ Privacy / Terms khớp với codebase."*
- *"Audit luồng đăng ký, xóa tài khoản, cookie và thanh toán của app theo `legal-vn`."*
- *"Soạn `TERMS_OF_SERVICE.md` và `PRIVACY_POLICY.md` cho ứng dụng mobile / SaaS mới từ source code hiện tại."*

Kiểm tra nhanh thư mục `docs/legal/` sau khi sinh:
```bash
python .agents/skills/legal-vn/scripts/validate_legal_docs.py docs/legal
```

---

## Lưu ý quan trọng & Bản quyền

- Phát hành theo giấy phép **MIT** ([LICENSE](./LICENSE)).
- Bộ skill này là **công cụ kỹ thuật — kiểm toán quy trình phần mềm**, giúp đội ngũ kỹ sư rà soát code và lập dự thảo tài liệu pháp lý chính xác với thực tế vận hành hệ thống. Nội dung sinh ra **không cấu thành tư vấn pháp lý chính thức**. Trước khi công bố thương mại hoặc làm thủ tục hành chính với cơ quan nhà nước (Bộ Công Thương, Bộ Công an...), chủ sở hữu cần bổ sung thông tin pháp nhân và nhờ **luật sư / chuyên gia pháp lý tại Việt Nam** thẩm định các mục gắn nhãn `NEEDS_LEGAL_REVIEW`.
