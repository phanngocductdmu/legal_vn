# KHUNG PHÁP LÝ SỐ VIỆT NAM THAM CHIẾU (2024–2026+)

> **Lưu ý quan trọng:** Bảng dưới đây tổng hợp các văn bản pháp luật trọng yếu thường tác động tới sản phẩm phần mềm, website, SaaS, mobile app và nền tảng số tại Việt Nam. Luôn kiểm tra văn bản hợp nhất/nghị định hướng dẫn mới nhất trên cổng chính thức và gắn nhãn `NEEDS_LEGAL_REVIEW` cho các đánh giá cần luật sư xác nhận chính thức.

---

## 1. Ma Trận Văn Bản Pháp Luật Cốt Lõi

| Lĩnh vực | Văn bản pháp lý chính | Hiệu lực tham chiếu | Nguồn tra cứu chính thức | Nhóm phần mềm bị tác động mạnh nhất |
|---|---|---|---|---|
| **Bảo vệ dữ liệu cá nhân** | **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15** & **Nghị định 356/2025/NĐ-CP** | `01/01/2026` | `vbpl.vn`, `vanban.chinhphu.vn`, `bocongan.gov.vn` | **Mọi phần mềm** có đăng ký tài khoản, OTP, OAuth, cookie tracking, lưu log IP, AI xử lý dữ liệu, chuyển dữ liệu ra cloud/dịch vụ nước ngoài. |
| **Thương mại điện tử** | **Luật Thương mại điện tử 122/2025/QH15** (+ các nghị định hướng dẫn như `NĐ 248/2026/NĐ-CP` — *cần xác minh hiệu lực chi tiết*) | `01/07/2026` (lộ trình e-KYC người bán cần kiểm tra văn bản hướng dẫn) | `moit.gov.vn`, `online.gov.vn`, `vbpl.vn` | Website/App bán hàng trực tiếp, SaaS thu phí online, sàn giao dịch trung gian cho nhiều người bán/nhà cung cấp, hệ thống đặt dịch vụ/thanh toán hộ. |
| **An ninh mạng & Thông tin trên mạng** | **Luật An ninh mạng 116/2025/QH15** & **Nghị định 147/2024/NĐ-CP** | NĐ 147: đang có hiệu lực; Luật 116: `01/07/2026` | `vanban.chinhphu.vn`, `mic.gov.vn` | Diễn đàn, mạng xã hội, trang cộng đồng, bình luận, đánh giá, hệ thống cho phép người dùng đăng bài/ảnh/video/tệp tin (UGC). |
| **Công nghiệp công nghệ số** | **Luật Công nghiệp công nghệ số 71/2025/QH15** | `01/01/2026` | `chinhphu.vn`, `vbpl.vn` | Nền tảng số, SaaS, điện toán đám mây, hệ thống AI, tài sản số, dịch vụ công nghệ số & cơ chế thử nghiệm (Sandbox). |
| **Quyền lợi người tiêu dùng** | **Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15** | `01/07/2024` | `vbpl.vn`, `vcca.gov.vn` | Mọi sản phẩm B2C có thu phí, gói thuê bao (Subscription), nạp điểm/credit nội bộ, hợp đồng điện tử/điều khoản mẫu. |
| **Sở hữu trí tuệ** | **Luật Sở hữu trí tuệ** (hợp nhất hiện hành) | Đang có hiệu lực | `vbpl.vn`, `ipvietnam.gov.vn` | Nền tảng cho phép người dùng tải lên mã nguồn, ảnh, video, tài liệu, sản phẩm hoặc dùng AI sinh nội dung. |

---

## 2. Ánh Xạ Nghĩa Vụ Kỹ Thuật Theo Nhóm Tính Năng Phần Mềm

| Nếu phần mềm có tính năng sau trong code... | Yêu cầu pháp lý cần đối chiếu | Hành động kỹ thuật & tài liệu đề xuất |
|---|---|---|
| **Đăng ký / Đăng nhập (Email, OTP, Google/GitHub/Apple OAuth)** | Đồng ý rõ ràng, tách biệt mục đích (`Luật 91/2025/QH15`, `NĐ 356/2025/NĐ-CP`) | Có checkbox xác nhận Terms/Privacy trước khi tạo phiên; không gom chung đồng ý quảng cáo/marketing; lưu bằng chứng phiên bản chính sách đã đồng ý (`UserConsents`). |
| **Cookie / Analytics / Tracking / Pixel bên thứ ba** | Minh bạch thu thập, quyền rút lại đồng ý | Phân biệt rõ cookie thiết yếu (phiên đăng nhập, bảo mật) với cookie phân tích/quảng cáo; ghi rõ trong `COOKIE_POLICY.md` & cho phép tắt/rút lại đồng ý. |
| **Lưu trữ / Xử lý qua nhà cung cấp nước ngoài (AWS, Cloudflare R2, Google, OpenAI, Resend, Sentry...)** | Đánh giá tác động xử lý / chuyển dữ liệu cá nhân ra nước ngoài (`DPIA` / `Cross-border`) | Liệt kê đầy đủ từng bên thứ ba, mục đích và loại dữ liệu trong `01_SYSTEM_DATA_INVENTORY.md` & `PRIVACY_POLICY.md`; gắn `NEEDS_LEGAL_REVIEW` cho hồ sơ gửi cơ quan chức năng. |
| **Quản lý tài khoản & Nút Xóa tài khoản** | Quyền xóa dữ liệu cá nhân & giữ lại dữ liệu bắt buộc theo luật chuyên ngành | Triển khai API & giao diện xóa tài khoản (có thể hẹn xóa VD 15–30 ngày và hủy nếu đăng nhập lại), dọn FK sạch sẽ, giải thích dữ liệu tài chính/nhật ký đồng ý được giữ lại theo luật định. |
| **Diễn đàn, Bình luận, Đăng bài, Upload ảnh/file** | Kiểm duyệt, lưu nhật ký, xử lý báo cáo vi phạm (`NĐ 147/2024/NĐ-CP`, `Luật 116/2025/QH15`) | Có nút Báo cáo vi phạm, log kiểm duyệt (`AuditLogs`), chặn file độc hại (magic-byte validation), sanitize XSS, công bố `COMMUNITY_GUIDELINES.md`. |
| **Thu phí trực tiếp / Nạp Credit / Sàn trung gian nhiều Maker-Seller** | Thông báo/đăng ký website TMĐT, minh bạch giá & hoàn tiền, e-KYC người bán (`Luật 122/2025/QH15`, `Luật 19/2023/QH15`) | Tách rõ trong Terms: thu hộ vs giới thiệu link ngoài vs bán gói nội bộ; không miễn trừ trách nhiệm trái luật; gắn `NEEDS_LEGAL_REVIEW` để luật sư phân loại nghĩa vụ với Bộ Công Thương. |
| **Tính năng AI (Chatbot, Tóm tắt, Search AI, Sinh nội dung)** | Minh bạch xử lý dữ liệu qua AI & bản quyền (`Luật 91/2025/QH15`, `Luật 71/2025/QH15`) | Ghi rõ trong Privacy Policy việc chỉ gửi ngữ cảnh tối thiểu (không gửi mật khẩu/PII nhạy cảm nếu không cần) tới nhà cung cấp AI nào. |
