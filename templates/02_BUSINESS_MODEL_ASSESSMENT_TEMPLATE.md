# 02 – BUSINESS MODEL ASSESSMENT (`{{APP_NAME}}`)

> Phân tích mô hình vận hành dựa trên tính năng **thực tế có trong source code** để xác định nghĩa vụ pháp lý tương ứng tại Việt Nam.

## 1. Mô hình vận hành hiện tại (`Verified` từ Source Code)
- **Loại hình phần mềm:** `{{SOFTWARE_TYPE}}` *(ví dụ: SaaS B2B/B2C, Website thương mại điện tử, Sàn kết nối trung gian, Mạng xã hội/Diễn đàn, Ứng dụng AI, Mobile App)*.
- **Luồng doanh thu / Giao dịch:** `{{MONETIZATION_MODEL}}` *(ví dụ: Miễn phí, Thuê bao định kỳ, Mua lẻ, Nạp điểm/Credit nội bộ, Sàn trung gian thu hộ/không thu hộ, Chuyển hướng liên kết ngoài)*.
- **Nội dung do người dùng tạo (UGC):** `{{UGC_SUMMARY}}` *(ví dụ: Có/Không cho đăng bài, bình luận, đánh giá, tải tệp, đăng sản phẩm/dịch vụ)*.
- **Xử lý dữ liệu qua AI & Bên thứ ba:** `{{AI_AND_VENDORS_SUMMARY}}`.

## 2. Điểm chưa xác minh / Cần chủ sở hữu trả lời
1. **Chủ thể pháp lý vận hành chính thức:** Tên công ty/hộ kinh doanh/cá nhân, Mã số thuế, Địa chỉ trụ sở, Email liên hệ Pháp lý / DPO (`[CẦN CHỦ SỞ HỮU BỔ SUNG]`).
2. **Định hướng thương mại sắp tới:** Phần mềm có dự kiến mở rộng thu hộ, bán hàng trực tiếp, lưu giữ tiền hộ bên thứ ba hay chia sẻ dữ liệu sang đối tác mới không?
3. **Các module chưa bật (nếu phát hiện code đang chờ/feature flag tắt):** Xác nhận trạng thái thương mại thực tế của từng module.

## 3. Vấn đề cần chuyên gia pháp lý đánh giá (`NEEDS_LEGAL_REVIEW`)
- *(Giữ các mục phù hợp với mô hình phần mềm)*:
  - Phân loại nghĩa vụ thông báo / đăng ký website hoặc ứng dụng theo **Luật Thương mại điện tử 122/2025/QH15** và văn bản hướng dẫn (kể cả lộ trình định danh/e-KYC người bán nếu là sàn trung gian).
  - Xác định nghĩa vụ cấp phép / quản lý thông tin mạng theo **Luật An ninh mạng 116/2025/QH15** & **Nghị định 147/2024/NĐ-CP** (nếu có khu vực cộng đồng, bình luận, mạng xã hội).
  - Đánh giá hồ sơ **Đánh giá tác động xử lý / chuyển dữ liệu cá nhân ra nước ngoài (DPIA)** theo **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15** & **Nghị định 356/2025/NĐ-CP** (nếu lưu trữ/xử lý qua Cloud, CDN, OAuth, Email, AI ở nước ngoài).
