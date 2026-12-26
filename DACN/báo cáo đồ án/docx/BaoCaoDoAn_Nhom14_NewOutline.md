# BÁO CÁO PHÂN TÍCH VÀ THIẾT KẾ PHẦN MỀM
## HỆ THỐNG SỐ HOÁ QUY TRÌNH LÀM VIỆC CỦA TRỢ LÝ CÔNG TÁC SINH VIÊN

**Giảng viên hướng dẫn:** KS. Nguyễn Trọng Hiếu
**Sinh viên thực hiện:**
1. Trần Gia Huy – 2312637 
2. Trần Quốc Khánh – 2312646
3. Nguyễn Nhất Minh – 2312690

---

## CHƯƠNG 1: TỔNG QUAN ĐỀ TÀI

### 1.1. Đặt vấn đề và lý do chọn đề tài
Trong bối cảnh chuyển đổi số giáo dục, việc ứng dụng công nghệ thông tin vào công tác vận hành tại các trường đại học là yêu cầu tất yếu. Hiện nay, Trợ lý Công tác sinh viên (CTSV) cấp khoa phụ trách khối lượng công việc hành chính lớn: tiếp nhận văn bản, phân công sinh viên, đôn đốc giáo viên chủ nhiệm (GVCN) và tổng hợp điểm rèn luyện. Tuy nhiên, quy trình làm việc hiện tại còn nhiều bất cập do phụ thuộc vào các công cụ rời rạc. Trợ lý phải tiếp nhận văn bản qua eOffice nhưng lại trao đổi công việc, gửi thông báo qua Email/Zalo cá nhân và quản lý danh sách phân công bằng bảng tính Excel dùng chung. Sự thiếu đồng bộ này dễ dẫn đến việc trôi thông tin, thất lạc tài liệu, trễ hạn xử lý và gây mất nhiều thời gian trong khâu đối soát minh chứng. Từ những hạn chế đó, đề tài "Xây dựng website hỗ trợ số hóa quy trình làm việc của Trợ lý CTSV" được đề xuất nhằm phát triển một giải pháp phần mềm chuyên biệt, quản lý tập trung và tự động hóa các khâu truyền đạt thông tin.

### 1.2. Mục tiêu nghiên cứu
Đề tài hướng đến việc chuyển hóa quy trình làm việc thủ công thành một hệ thống web hiện đại, khép kín. Các mục tiêu cụ thể bao gồm:
- Số hóa quy trình soạn thảo và giao việc, liên kết chặt chẽ với mã văn bản từ hệ thống eOffice.
- Tự động hóa quá trình gửi thư điện tử (email) thông báo và nhắc nhở thời hạn hoàn thành công việc đến GVCN.
- Quản lý tập trung tệp tin đính kèm và lịch sử tương tác công việc.
- Hỗ trợ phân công trực tiếp sinh viên tham gia sự kiện dựa trên dữ liệu đồng bộ từ hệ thống đào tạo, phục vụ theo dõi và điểm danh.

### 1.3. Phạm vi và đối tượng nghiên cứu
Phạm vi của hệ thống tập trung vào các chức năng cốt lõi phục vụ nghiệp vụ của Trợ lý CTSV (đóng vai trò quản trị) và GVCN (đóng vai trò tiếp nhận thông báo). Hệ thống hỗ trợ khởi tạo chiến dịch, soạn email, đính kèm tài liệu và phân công sinh viên. Đề tài không đi sâu vào việc tái xây dựng hệ thống eOffice của cấp trường, không can thiệp vào nghiệp vụ tài chính - học phí và chưa triển khai cổng đăng nhập độc lập dành cho từng cá nhân sinh viên.

---

## CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG

### 2.1. Khảo sát quy trình nghiệp vụ
Quy trình hiện tại: Trợ lý CTSV tiếp nhận công văn từ ban giám hiệu qua eOffice $\rightarrow$ Tải file đính kèm về máy $\rightarrow$ Mở Gmail/Zalo soạn thông báo gửi GVCN $\rightarrow$ Tạo file Excel trắng gửi vào group Zalo để các lớp điền danh sách sinh viên tham gia $\rightarrow$ Cuối kỳ, mở lại file Excel để rà soát cộng điểm rèn luyện. Quy trình này phân mảnh, thiếu cơ chế nhắc việc tự động và tiềm ẩn rủi ro ghi đè dữ liệu trên Excel.

### 2.2. Kiến trúc tổng thể
Hệ thống được phát triển dựa trên kiến trúc Client-Server hiện đại, phân tách rõ ràng giữa giao diện người dùng (Frontend) và máy chủ xử lý nghiệp vụ (Backend). Giao tiếp giữa hai thành phần được thực hiện thông qua chuẩn RESTful API, giúp hệ thống dễ dàng mở rộng và bảo trì.

### 2.3. Công nghệ Backend và Cơ sở dữ liệu
- **Node.js & Express.js:** Đóng vai trò máy chủ API xử lý logic nghiệp vụ như tạo công việc, upload file và gửi email.
- **Multer:** Thư viện Node.js được tích hợp để xử lý luồng dữ liệu tải lên (multipart/form-data), hỗ trợ lưu trữ tệp đính kèm văn bản an toàn.
- **PostgreSQL (Supabase):** Hệ quản trị CSDL quan hệ mạnh mẽ, đảm bảo tính toàn vẹn dữ liệu thông qua các ràng buộc khóa ngoại (Foreign Keys) nghiêm ngặt giữa công việc, sinh viên và lớp học.

### 2.4. Công nghệ Frontend
- **ReactJS & Vite:** Xây dựng giao diện Single Page Application (SPA), giúp thao tác chuyển trang mượt mà không cần tải lại toàn bộ tài nguyên.
- **Ant Design (AntD):** Thư viện thành phần UI phong phú, cung cấp các bộ DataGrid, Modal, Form chuẩn mực.
- **Kỹ thuật State Management:** Giữ trạng thái (mount thường trực) cho khu vực Workspace, giúp lưu trữ dữ liệu đang soạn thảo dang dở khi người dùng chuyển sang màn hình khác.

---

## CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

### 3.1. Đặc tả yêu cầu hệ thống
Hệ thống cần đáp ứng các yêu cầu chức năng cốt lõi:
- **Quản lý danh mục:** Đồng bộ sinh viên và lớp học qua DLU Proxy, quản lý giáo viên.
- **Quản lý công việc:** Tiếp nhận văn bản, thiết lập thời hạn (deadline) và mức độ ưu tiên.
- **Giao việc và Phân công:** Hỗ trợ tính năng soạn thảo thư điện tử tích hợp, gửi thông báo hàng loạt và gán danh sách sinh viên trực tiếp vào chiến dịch.
Về yêu cầu phi chức năng: Giao diện cần trực quan, tối ưu không gian làm việc (hỗ trợ độ phân giải lớn lên đến 1600px cho vùng Workspace).

### 3.2. Mô hình hóa yêu cầu (Use Case)
Hệ thống xác định hai tác nhân (Actor) chính: Trợ lý CTSV và GVCN. Use Case cốt lõi nhất là "Tạo công việc và Gửi Email", bao gồm các bước: Nhập tiêu đề, đính kèm tài liệu, chọn danh sách GVCN nhận tin, hệ thống tự động ghi lại lịch sử gửi và cập nhật trạng thái thành "Đã gửi". Một Use Case quan trọng khác là "Phân công sinh viên", nơi trợ lý mở danh sách lớp, chọn các sinh viên tham gia sự kiện, hệ thống ghi nhận trạng thái "Được phân công" nhằm quản lý vòng đời điểm danh sau này.

### 3.3. Thiết kế cơ sở dữ liệu
Mô hình dữ liệu quan hệ được thiết kế chặt chẽ với 8 bảng chính:
1. **classes, teachers, students:** Lưu trữ thực thể cơ bản.
2. **tasks:** Bảng trung tâm lưu trữ thông tin công việc, loại việc (ThongBaoDon, ChienDichPhanCong), thời hạn và trạng thái.
3. **task_attachments:** Chứa dữ liệu về tệp đính kèm.
4. **task_recipients:** Danh sách email nhận thông báo.
5. **email_reminders:** Lưu lịch sử các chiến dịch email đã được phát đi.
6. **task_assignments:** Bảng trung gian theo dõi tiến độ tham gia sự kiện của sinh viên (id, task_id, student_id, status, note).

---

## CHƯƠNG 4: XÂY DỰNG VÀ TRIỂN KHAI ỨNG DỤNG

### 4.1. Tổ chức giao diện người dùng
Hệ thống từ bỏ mô hình Sidebar truyền thống để sử dụng Top-Navigation, mở rộng tối đa vùng làm việc. 
- **Màn hình Dashboard:** Trực quan hóa số liệu bằng biểu đồ Recharts, cảnh báo công việc quá hạn.
- **Màn hình Workspace:** Chia làm hai khu vực rõ rệt. Cột trái thiết lập nguồn gốc văn bản, người nhận. Cột phải tích hợp trình soạn thảo EmailEditor và khu vực kéo thả tệp đính kèm. Kỹ thuật `display: none` được áp dụng khéo léo để Workspace chạy ngầm, không làm mất dữ liệu nháp khi người dùng thao tác ở trang khác.

### 4.2. Tích hợp và Tự động hóa
- **Đồng bộ DLU API:** Giao tiếp với API hệ thống trường để cập nhật danh sách sinh viên mới nhất thay vì nhập liệu thủ công.
- **Luồng xử lý Phân công (Task Assignments):** Áp dụng kỹ thuật truy vấn cập nhật hàng loạt (Bulk Insert) kèm cơ chế giải quyết xung đột (ON CONFLICT DO NOTHING), đảm bảo việc gán hàng trăm sinh viên vào sự kiện diễn ra nhanh chóng, không bị lỗi trùng lặp dữ liệu.

---

## CHƯƠNG 5: KIỂM THỬ VÀ ĐÁNH GIÁ

### 5.1. Đánh giá kết quả
Hệ thống đã hiện thực hóa thành công chu trình quản lý khép kín. Các thử nghiệm cho thấy nền tảng web phản hồi mượt mà, việc tải lên tệp tin và thiết lập danh sách phân công hoạt động ổn định. Giao diện hai cột ở màn hình Soạn thảo mang lại trải nghiệm tiện dụng, thay thế hoàn toàn thói quen đính kèm file thủ công trên Gmail. Khung CSDL thiết kế chuẩn hóa giúp dữ liệu nhất quán, sẵn sàng cho việc trích xuất báo cáo điểm rèn luyện.

---

## CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

### 6.1. Kết luận
Đề tài đã giải quyết đúng "nỗi đau" của Trợ lý CTSV thông qua việc hợp nhất các công cụ liên lạc và quản lý danh sách rời rạc thành một luồng xử lý phần mềm duy nhất. Bằng việc áp dụng các công nghệ web hiện đại (React, Node.js), hệ thống không chỉ nâng cao hiệu suất công việc hành chính mà còn giúp nhóm nghiên cứu rèn luyện kỹ năng phân tích thiết kế phần mềm thực tiễn.

### 6.2. Hướng phát triển tương lai
Trong giai đoạn tiếp theo, hệ thống sẽ được nâng cấp khả năng kết nối trực tiếp với giao thức SMTP để gửi thư điện tử thực tế. Đồng thời, nghiên cứu tích hợp trí tuệ nhân tạo (AI) hỗ trợ tự động bóc tách nội dung từ tệp văn bản PDF đầu vào để sinh nội dung thư nhắc nhở, và mở rộng thêm phân hệ cho sinh viên tự đăng nhập để theo dõi lịch trình sự kiện.

---
*(Tài liệu này được định dạng theo cấu trúc Báo cáo kỹ thuật phần mềm hiện đại)*
