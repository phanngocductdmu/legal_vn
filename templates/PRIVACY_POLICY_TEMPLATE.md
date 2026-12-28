# CHÍNH SÁCH BẢO MẬT DỮ LIỆU CÁ NHÂN — {{APP_NAME}} (DỰ THẢO)
*Phiên bản: {{POLICY_VERSION}} | Ngày cập nhật: {{EFFECTIVE_DATE}} | Chủ thể vận hành: `{{LEGAL_ENTITY_OR_PLACEHOLDER}}`*

1. **Phạm vi áp dụng**: Mô tả cách `{{APP_NAME}}` (`{{APP_URL}}`) thu thập, sử dụng, lưu trữ, chia sẻ và bảo vệ dữ liệu cá nhân phù hợp với **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15**, **Nghị định 356/2025/NĐ-CP** và pháp luật liên quan tại Việt Nam.
2. **Loại dữ liệu cá nhân thu thập** *(chỉ giữ các nhóm thực tế có trong `01_SYSTEM_DATA_INVENTORY.md`)*:
   - *Dữ liệu do người dùng cung cấp trực tiếp*: `{{DIRECT_USER_DATA}}` (ví dụ: họ tên, email, tên hiển thị, ảnh đại diện, nội dung tải lên).
   - *Dữ liệu từ nhà cung cấp đăng nhập bên thứ ba (OAuth)* *(nếu có)*: `{{OAUTH_PROVIDERS_AND_SCOPES}}`.
   - *Dữ liệu phát sinh trong quá trình sử dụng*: `{{USAGE_DATA}}` (ví dụ: lịch sử thao tác, lịch sử đồng ý chính sách `UserConsents`, thông tin đơn hàng/giao dịch nếu có).
   - *Dữ liệu kỹ thuật*: Địa chỉ IP (phục vụ bảo mật/chống tấn công/rate-limit), cookie phiên đăng nhập, thông tin trình duyệt/thiết bị tối thiểu.
3. **Mục đích xử lý dữ liệu**: Vận hành tài khoản, xác thực và bảo vệ an toàn hệ thống, cung cấp đúng tính năng phần mềm, đối soát thanh toán (nếu có), gửi thông báo giao dịch/OTP, và thực hiện nghĩa vụ pháp lý.
4. **Chia sẻ & Chuyển dữ liệu với bên thứ ba**:
   - Liệt kê đúng các bên xử lý dữ liệu thực tế tìm thấy trong code: `{{THIRD_PARTY_PROCESSORS_LIST}}` (ví dụ hạ tầng lưu trữ/CDN, dịch vụ email OTP, cổng thanh toán, dịch vụ AI, đo lường lỗi).
   - Lưu ý đánh giá tác động chuyển dữ liệu xuyên biên giới (`NEEDS_LEGAL_REVIEW` nếu hạ tầng/nhà cung cấp đặt máy chủ ngoài Việt Nam).
5. **Thời gian lưu trữ & Cơ chế bảo vệ**:
   - Dữ liệu được lưu trữ trong thời gian cần thiết để cung cấp dịch vụ hoặc theo thời hạn pháp luật quy định (kế toán, thuế, an ninh mạng).
   - Áp dụng các biện pháp bảo vệ kỹ thuật: mã hóa đường truyền HTTPS/TLS, băm mật khẩu, kiểm soát truy cập theo vai trò (RBAC), chống IDOR/SSRF/XSS, sao lưu an toàn.
6. **Quyền của chủ thể dữ liệu**:
   - Quyền được biết, đồng ý hoặc rút lại đồng ý đối với các mục đích không bắt buộc (`{{CONSENT_SETTINGS_ROUTE}}`).
   - Quyền truy cập, chỉnh sửa thông tin cá nhân và yêu cầu xóa tài khoản/dữ liệu (`{{DELETION_ROUTE}}`).
   - Quyền khiếu nại và yêu cầu bảo vệ dữ liệu theo quy định pháp luật.
7. **Thông tin liên hệ DPO / Bộ phận Bảo vệ Dữ liệu**: `{{DPO_CONTACT_OR_PLACEHOLDER}}`.
