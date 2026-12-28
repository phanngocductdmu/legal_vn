# FINAL LEGAL & POLICY REPORT — {{APP_NAME}}

**Trạng thái:** `{{STATUS_VD: READY FOR LEGAL REVIEW}}`  
**Ngày báo cáo:** `{{REPORT_DATE}}`

## 1. Tóm tắt hiện trạng & Các thay đổi chính
- Đánh giá mức độ khớp giữa chính sách hiện tại (`{{LEGAL_ROUTES}}`) với codebase thực tế (`{{STACK_SUMMARY}}`).
- Tóm tắt các lỗ hổng kỹ thuật-pháp lý đã phát hiện và khắc phục (nếu có).

## 2. Bộ tài liệu dự thảo đã tạo / cập nhật
1. `01_SYSTEM_DATA_INVENTORY.md`
2. `02_BUSINESS_MODEL_ASSESSMENT.md`
3. `03_LEGAL_RESEARCH.md`
4. `TERMS_OF_SERVICE.md`
5. `PRIVACY_POLICY.md`
6. `COOKIE_POLICY.md`
7. `ACCOUNT_DELETION_POLICY.md`
8. *(Nếu có UGC)* `COMMUNITY_GUIDELINES.md` / `CONTENT_SUBMISSION_POLICY.md`

## 3. Thông tin chủ sở hữu cần bổ sung trước khi công bố (`[CẦN CHỦ SỞ HỮU BỔ SUNG]`)
1. Tên pháp nhân / cá nhân vận hành, Mã số thuế, Địa chỉ trụ sở.
2. Email liên hệ pháp lý / DPO & kênh tiếp nhận khiếu nại chính thức.
3. Xác nhận định hướng thương mại cho các module đang ở trạng thái chuẩn bị / chưa bật.

## 4. Hạng mục cần luật sư thẩm định (`NEEDS_LEGAL_REVIEW`)
- Phân loại nghĩa vụ thương mại điện tử / nền tảng trung gian theo **Luật TMĐT 122/2025/QH15** và văn bản hướng dẫn.
- Hồ sơ Đánh giá tác động xử lý / chuyển dữ liệu cá nhân ra nước ngoài theo **Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15** & **Nghị định 356/2025/NĐ-CP**.
- Nghĩa vụ kiểm duyệt thông tin mạng theo **Luật An ninh mạng 116/2025/QH15** & **Nghị định 147/2024/NĐ-CP** (nếu có cộng đồng/UGC).

## 5. Kết quả kiểm tra kỹ thuật
- **Typecheck / Build / Tests:** `{{VERIFIED_TEST_RESULTS}}`
- **Secret Hygiene:** Không chứa thông tin nhạy cảm (`API key`, `password`, `token`, `PII`) trong toàn bộ báo cáo & template.
