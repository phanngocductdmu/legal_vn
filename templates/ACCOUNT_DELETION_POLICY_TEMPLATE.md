# CHÍNH SÁCH XÓA TÀI KHOẢN & DỮ LIỆU — {{APP_NAME}} (DỰ THẢO)
*Phiên bản: {{POLICY_VERSION}} | Ngày cập nhật: {{EFFECTIVE_DATE}}*

1. **Cách gửi yêu cầu xóa**: Người dùng đăng nhập vào tài khoản → truy cập `{{ACCOUNT_SETTINGS_PATH}}` → chọn **Xóa tài khoản** (endpoint: `{{DELETION_ENDPOINT}}`) hoặc liên hệ `{{SUPPORT_EMAIL_OR_PLACEHOLDER}}`.
2. **Thời gian chờ xử lý (`Grace Period`)** *(nếu áp dụng cơ chế hẹn xóa, ví dụ 30 ngày)*: Tài khoản được chuyển sang trạng thái chờ xóa trong **{{GRACE_PERIOD_DAYS}} ngày** (`DeletionScheduledAt`). *(Hoặc ghi rõ nếu xóa ngay lập tức).*
3. **Hủy yêu cầu xóa**: Trong thời gian chờ, nếu người dùng đăng nhập lại thành công, hệ thống tự động hủy lịch xóa và khôi phục trạng thái hoạt động bình thường *(nếu hỗ trợ)*.
4. **Xử lý dữ liệu khi hết hạn chờ**: Tác vụ nền (`{{CLEANUP_JOB_NAME}}`) thực thi dọn dẹp/ẩn danh hóa dữ liệu tài khoản và xóa tệp media liên quan trên `{{OBJECT_STORAGE}}` trong transaction an toàn.
5. **Dữ liệu lưu giữ theo nghĩa vụ pháp lý**: Hóa đơn tài chính, chứng từ thanh toán, nhật ký kiểm duyệt/bảo mật hoặc lịch sử đồng ý pháp lý (`UserConsents`) có thể được lưu giữ tối thiểu theo thời hạn luật kế toán/thuế/an ninh mạng Việt Nam yêu cầu (đã tách/ẩn danh thông tin định danh không cần thiết).
