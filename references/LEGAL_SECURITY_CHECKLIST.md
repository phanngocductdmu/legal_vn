# TECHNICAL-LEGAL COMPLIANCE & SECURITY CHECKLIST

Checklist tổng quát áp dụng cho mọi stack (Next.js/React/Vue + .NET/Node.js/Go/Python + SQL/NoSQL) khi audit tuân thủ pháp lý Việt Nam gắn với an toàn hệ thống.

---

## 1. Consent Gate & Audit Trail (`Luật BVDLCN 91/2025/QH15`)
- [ ] **Chặn đăng nhập khi chưa đồng ý điều khoản**: Mọi luồng tạo tài khoản hoặc đăng nhập lần đầu (Email/Pass, Email OTP, Google/GitHub/Apple OAuth, One-Tap) đều yêu cầu xác nhận rõ ràng Terms & Privacy (không tick sẵn `checked = true` cho các mục tùy chọn).
- [ ] **Tách biệt consent bắt buộc và tùy chọn**: `TermsOfService` + `PrivacyPolicy` tách khỏi `Marketing`, `OptionalAnalytics`, `CookieOptional`.
- [ ] **Bảng lịch sử đồng ý bất biến tương đối (append-only)**: Lưu tối thiểu `UserId`, `ConsentType`, `PolicyVersion`, `ConsentStatus` (`Accepted`/`Withdrawn`), `AcceptedAt`, `WithdrawnAt`, `ConsentSource`.
- [ ] **API tự phục vụ**: Người dùng đăng nhập xem được lịch sử đồng ý (`GET /api/consents/me`) và rút lại các đồng ý tùy chọn (`POST /api/consents/{id}/withdraw`) với kiểm tra sở hữu chống IDOR.

## 2. Account Deletion & Right to Erasure
- [ ] **Có giao diện & API xóa tài khoản rõ ràng** trong cài đặt hồ sơ (không bắt user phải gửi email thủ công mới được xóa nếu hệ thống vận hành tự động).
- [ ] **Cơ chế hẹn xóa & hủy (nếu dùng grace period)**: Nếu đặt lịch xóa (ví dụ `DeletionScheduledAt = now + 30 days`), khi user đăng nhập lại trong thời gian chờ phải hủy lịch xóa tự động và thông báo rõ.
- [ ] **Cleanup Job chạy trong Transaction**: Dọn sạch dữ liệu cá nhân & xử lý đúng ràng buộc khóa ngoại (xóa hoặc ẩn danh hóa bản ghi phụ thuộc), giải phóng media trên Object Storage (S3/R2).
- [ ] **Bảo toàn dữ liệu luật định**: Hóa đơn tài chính/giao dịch thanh toán hoặc log đồng ý bắt buộc được tách/ẩn danh hợp lý để không vi phạm luật kế toán/thuế/an ninh mạng.

## 3. Minors & Age Verification Consistency
- [ ] **Thống nhất độ tuổi tối thiểu** (ví dụ đủ `16` tuổi trở lên hoặc `18` tuổi tùy đối tượng phần mềm) trên cả UI đăng ký, `TERMS_OF_SERVICE.md`, `PRIVACY_POLICY.md` và metadata.

## 4. Security Guards Tied to Legal Obligations
- [ ] **Authorization & Anti-IDOR**: Mọi endpoint thao tác dữ liệu cá nhân, đơn hàng, consent, xóa tài khoản đều lấy `UserId` từ JWT/Session phía server, không tin `userId` gửi từ body/query.
- [ ] **SSRF Protection**: Nếu phần mềm cho phép người dùng nhập URL website/webhook/avatar để server fetch metadata hoặc kiểm tra kết nối, bắt buộc phân giải DNS và chặn loopback (`127.0.0.1`, `::1`), RFC1918 (`10/8`, `172.16/12`, `192.168/16`), link-local/cloud metadata (`169.254.169.254`), non-HTTP schemes (`file://`, `ftp://`).
- [ ] **XSS & UGC Sanitization**: Nội dung cộng đồng/bình luận render Markdown phải tắt HTML thô nguy hiểm, kiểm tra protocol URL (`https://`, `http://`), tránh false-positive autolink biến lỗi gõ phím thành link ngoài.
- [ ] **Webhook & Payment Integrity**: Webhook cổng thanh toán kiểm tra chữ ký HMAC (so sánh constant-time), cửa sổ thời gian chống replay và idempotency transaction DB.
- [ ] **Rate Limiting & Security Headers**: Áp dụng rate limit theo IP/User cho Login, OTP, Search, Upload; bật HSTS, `X-Frame-Options`/`CSP`, `Referrer-Policy`.
- [ ] **Secret Hygiene**: Tuyệt đối không ghi mật khẩu, OTP, JWT, API key, thông tin thẻ/thanh toán vào log ứng dụng hay tài liệu pháp lý.
