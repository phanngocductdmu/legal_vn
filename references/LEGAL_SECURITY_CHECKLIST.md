# TECHNICAL-LEGAL COMPLIANCE & SECURITY CHECKLIST

Checklist tổng quát áp dụng cho mọi stack (Next.js/React/Vue + React Native/Flutter + .NET/Node.js/Go/Python + SQL/NoSQL) khi audit tuân thủ pháp lý Việt Nam gắn với an toàn hệ thống.

---

## 1. Consent Gate & Audit Trail (`Luật BVDLCN 91/2025/QH15`)
- [ ] **Chặn đăng nhập khi chưa đồng ý điều khoản**: Mọi luồng tạo tài khoản hoặc đăng nhập lần đầu (Email/Pass, OTP, Google/GitHub/Apple OAuth, **kể cả Google One-Tap / Quick-Login Prompt tự động**) đều yêu cầu xác nhận rõ ràng Terms & Privacy trước khi khởi tạo prompt/gửi token; không tick sẵn `checked = true` cho các mục tùy chọn.
- [ ] **Tách biệt consent bắt buộc và tùy chọn**: `TermsOfService` + `PrivacyPolicy` tách khỏi `Marketing`, `OptionalAnalytics`, `CookieOptional`, `AiTraining`.
- [ ] **Kiểm chứng nối thông FE ↔ BE (`End-to-End Wiring`)**: Không để endpoint Consent tồn tại "chết" ở Backend; xác minh Frontend thực sự gọi API ghi nhận (`POST /api/consents` sau login/OAuth callback) và có trang Cài đặt (`/settings`) cho user xem lịch sử + rút lại đồng ý tùy chọn.
- [ ] **Bảng lịch sử đồng ý append-only**: Lưu tối thiểu `UserId`, `ConsentType`, `PolicyVersion`, `ConsentStatus` (`Accepted`/`Withdrawn`), `AcceptedAt`, `WithdrawnAt`, `ConsentSource`, kèm validate độ dài/enum ở BE.
- [ ] **API tự phục vụ**: Người dùng đăng nhập xem được lịch sử đồng ý (`GET /api/consents/me`) và rút lại các đồng ý tùy chọn (`POST /api/consents/{id}/withdraw`) với kiểm tra sở hữu chống IDOR.

## 2. Account Deletion & Mobile Store Compliance
- [ ] **Có giao diện & API xóa tài khoản rõ ràng** trong cài đặt hồ sơ (không ép gửi email thủ công nếu hệ thống vận hành tự động).
- [ ] **Tuân thủ App Store & Google Play (nếu có Mobile App)**: Hỗ trợ xóa tài khoản trực tiếp **trong ứng dụng** (Apple 5.1.1(v)) VÀ có trang web công khai cho phép yêu cầu xóa / đọc chính sách xóa (Google Play Data Safety).
- [ ] **Cơ chế hẹn xóa & hủy đồng bộ mọi luồng Login**: Nếu đặt lịch xóa (ví dụ `DeletionScheduledAt = now + 30 days`), phải kiểm tra **toàn bộ** handler đăng nhập (Password Login, Email OTP, Google OAuth/One-Tap, GitHub/Apple OAuth) đều tự động reset `DeletionScheduledAt = null` khi user đăng nhập lại.
- [ ] **Cleanup Job chạy trong Transaction**: Dọn sạch hoặc ẩn danh hóa dữ liệu cá nhân, xử lý đúng khóa ngoại (FK), xóa tệp media trên Object Storage (S3/R2).
- [ ] **Bảo toàn dữ liệu luật định**: Hóa đơn tài chính/giao dịch thanh toán hoặc log đồng ý bắt buộc được tách/ẩn danh hợp lý theo luật kế toán/thuế/an ninh mạng.

## 3. Minors, Sensitive Data & B2B Separation
- [ ] **Thống nhất độ tuổi tối thiểu** (ví dụ đủ `16` tuổi trở lên hoặc `18` tuổi tùy tính chất dịch vụ) trên UI đăng ký, `TERMS_OF_SERVICE.md`, `PRIVACY_POLICY.md` và metadata.
- [ ] **Bảo vệ dữ liệu nhạy cảm** (nếu thu thập CCCD/e-KYC, sinh trắc học, vị trí, sức khỏe): Mã hóa, kiểm soát truy cập chặt, đặt lịch xóa dữ liệu thô không còn cần thiết sau xác minh.
- [ ] **B2B SaaS (nếu có khách hàng tổ chức)**: Tách quyền tenant isolation và chuẩn bị phụ lục xử lý dữ liệu (DPA) minh bạch danh sách Sub-processors.

## 4. Security Guards Tied to Legal Obligations
- [ ] **Authorization & Anti-IDOR**: Mọi endpoint thao tác dữ liệu cá nhân, đơn hàng, consent, xóa tài khoản đều lấy `UserId` từ JWT/Session phía server, không tin `userId` từ body/query.
- [ ] **SSRF Protection**: Mọi tính năng fetch URL người dùng nhập (metadata, webhook, avatar) phải kiểm tra DNS và chặn loopback (`127.0.0.1`, `::1`), RFC1918 (`10/8`, `172.16/12`, `192.168/16`), cloud metadata (`169.254.169.254`), non-HTTP schemes (`file://`, `ftp://`).
- [ ] **XSS & UGC Sanitization**: Render Markdown/UGC phải tắt HTML thô nguy hiểm, kiểm tra protocol URL (`https://`, `http://`), tránh false-positive autolink biến lỗi gõ phím thành link ngoài.
- [ ] **Webhook & Payment Integrity**: Webhook thanh toán kiểm tra chữ ký HMAC (constant-time), cửa sổ replay và idempotency DB.
- [ ] **Rate Limiting & Security Headers**: Áp dụng rate limit theo IP/User cho Login, OTP, Search, Upload; bật HSTS, `X-Frame-Options`/`CSP`, `Referrer-Policy`.
- [ ] **Secret Hygiene**: Không ghi mật khẩu, OTP, JWT, API key, thông tin thanh toán vào log ứng dụng hay tài liệu pháp lý.
