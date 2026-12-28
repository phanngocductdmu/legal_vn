# 01 – SYSTEM DATA INVENTORY (`{{APP_NAME}}`)

> Điền bảng này **100% từ source code thực tế** (Database Schema / Entities / Controllers / Frontend Forms / Third-party SDKs). Không liệt kê công nghệ hoặc luồng thu thập dữ liệu không tồn tại trong codebase.

| Hạng mục | Dữ liệu / Chức năng | Nguồn phát sinh | Nơi lưu trữ | Mục đích xử lý | Bên có thể tiếp cận | Trạng thái xác minh |
|---|---|---|---|---|---|---|
| Hồ sơ tài khoản | `{{PROFILE_FIELDS_VD: FullName, Email, Username, Phone, AvatarUrl}}` | Đăng ký, OAuth, Chỉnh sửa hồ sơ | `{{DB_TYPE}}` (`{{USERS_TABLE}}`) | Định danh, hiển thị hồ sơ, liên hệ | Người dùng / Nội bộ / Công khai một phần | `VERIFIED` (`{{FILE_PATH}}`) |
| Xác thực & Phiên | `{{AUTH_TOKENS_VD: PasswordHash, AccessToken, RefreshToken, OTP}}` | Đăng nhập Email / OTP / OAuth | Cookie `HttpOnly`, Redis / DB | Duy trì phiên đăng nhập & bảo mật | Hệ thống BE / FE | `VERIFIED` (`{{FILE_PATH}}`) |
| Lịch sử đồng ý | `UserId`, `ConsentType`, `PolicyVersion`, `ConsentStatus`, `AcceptedAt`, `WithdrawnAt` | Trang đăng ký / Cài đặt quyền riêng tư | `{{DB_TYPE}}` (`{{CONSENTS_TABLE}}`) | Bằng chứng đồng ý & rút lại đồng ý | Người dùng & Admin | `VERIFIED / MISSING` |
| Xóa tài khoản | `DeletionScheduledAt` / API xóa tài khoản | Trang hồ sơ / Cài đặt | `{{DB_TYPE}}` + Cleanup Worker | Thực thi quyền xóa dữ liệu cá nhân | Hệ thống & Background Job | `VERIFIED / MISSING` |
| Nội dung & Media người dùng tạo | `{{UGC_FIELDS_VD: Bài viết, Bình luận, Sản phẩm, Tệp tải lên}}` | Form tạo nội dung / Upload | Database, `{{OBJECT_STORAGE}}` | Hiển thị nội dung theo chức năng phần mềm | Công khai / Nhóm quyền tương ứng | `VERIFIED / N/A` |
| Thanh toán & Đơn hàng *(nếu có)* | `{{PAYMENT_TABLES_VD: Orders, Transactions, Invoices}}` | Thanh toán / Đăng ký gói / Nạp credit | `{{DB_TYPE}}`, `{{PAYMENT_GATEWAY}}` | Đối soát giao dịch, xuất hóa đơn, kế toán | Hệ thống, Cổng thanh toán | `VERIFIED / N/A` |
| AI / Xử lý thông minh *(nếu có)* | Prompt, ngữ cảnh gửi API AI | Tính năng AI trong app | Log / Cache / Provider | Sinh nội dung, gợi ý, tìm kiếm | `{{AI_PROVIDER_VD: OpenAI/Gemini}}` | `VERIFIED / N/A` |
| Email, Thông báo & Analytics | Sự kiện truy cập, Email OTP/CSKH | Trình duyệt / Backend Worker | Database / Log, `{{EMAIL_PROVIDER}}` | Đo lường lỗi/hiệu năng, gửi OTP | `{{ANALYTICS_OR_EMAIL_VENDORS}}` | `VERIFIED / PARTIAL` |
