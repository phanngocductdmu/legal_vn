# CHÍNH SÁCH COOKIE & BỘ NHỚ TRÌNH DUYỆT — {{APP_NAME}} (DỰ THẢO)
*Phiên bản: {{POLICY_VERSION}} | Ngày cập nhật: {{EFFECTIVE_DATE}}*

1. **Cookie & Bộ nhớ thiết yếu (Strictly Necessary)**:
   - Liệt kê đúng các cookie/token xác thực thực tế trong codebase: `{{ESSENTIAL_COOKIES_LIST}}` (ví dụ `access_token`, `refresh_token`, `csrf_token` với thuộc tính `HttpOnly`, `SameSite`, `Secure`) dùng để duy trì đăng nhập và bảo vệ an toàn phiên làm việc.
2. **Lưu trữ giao diện cục bộ (`localStorage` / `sessionStorage`)** *(nếu có)*:
   - Lưu tùy chọn giao diện (Dark/Light mode), ngôn ngữ hiển thị hoặc trạng thái UI tạm thời để nâng cao trải nghiệm.
3. **Cookie / SDK bên thứ ba (Tùy chọn / Bảo mật)** *(chỉ liệt kê nếu thực tế có tích hợp)*:
   - Bảo mật biên / Chống bot: `{{SECURITY_VENDORS_VD: Cloudflare / Turnstile}}`.
   - Đăng nhập OAuth / Phân tích lưu lượng: `{{OPTIONAL_COOKIES_LIST_OR_NONE}}`.
4. **Cách quản lý & Từ chối Cookie**: Người dùng có thể xóa hoặc chặn cookie trong cài đặt trình duyệt, hoặc tắt các tùy chọn phân tích không thiết yếu tại `{{PRIVACY_PREFERENCES_URL}}`. Lưu ý: việc tắt cookie thiết yếu sẽ làm gián đoạn chức năng đăng nhập và bảo mật tài khoản.
