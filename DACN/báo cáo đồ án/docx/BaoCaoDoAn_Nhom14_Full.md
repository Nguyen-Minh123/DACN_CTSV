# BÁO CÁO PHÂN TÍCH VÀ THIẾT KẾ PHẦN MỀM
## HỆ THỐNG SỐ HOÁ QUY TRÌNH LÀM VIỆC CỦA TRỢ LÝ CÔNG TÁC SINH VIÊN

**Giảng viên hướng dẫn:** KS. Nguyễn Trọng Hiếu
**Sinh viên thực hiện:**
1. Trần Gia Huy – 2312637 
2. Trần Quốc Khánh – 2312646
3. Nguyễn Nhất Minh – 2312690

---

## CHƯƠNG 1: GIỚI THIỆU BÀI TOÁN

### 1.1. Đặt vấn đề
Công tác sinh viên tại các trường Đại học bao gồm nhiều nhiệm vụ thường xuyên và phát sinh như tiếp nhận, xử lý thông tin sinh viên; lập kế hoạch; thực hiện thông báo; tổng hợp báo cáo; theo dõi hồ sơ và phối hợp giữa các cá nhân, đơn vị liên quan. Hiện tại, Trợ lý Công tác sinh viên (CTSV) chủ yếu quản lý công việc thủ công, rời rạc trên nhiều kênh:
- **eOffice:** Nhận văn bản hành chính nhưng không có công cụ liên kết trực tiếp để giao việc.
- **Google Sheets/Forms:** Phân công sinh viên tham gia sự kiện, dễ bị ghi đè, sai sót và rủi ro bảo mật thông tin.
- **Thư mục Local:** Lưu trữ file đính kèm phân tán, khó tra cứu lại theo từng sự kiện.
- **Gmail/Zalo:** Biên soạn và gửi thông báo, nhắc việc thủ công, dễ trôi tin nhắn và khó theo dõi tiến độ.

Những hạn chế này dẫn đến việc mất nhiều thời gian tổng hợp, dễ bỏ sót công việc và khó khăn trong việc đánh giá hiệu quả, đặc biệt là việc tổng hợp minh chứng cộng điểm rèn luyện cho sinh viên. Điều này cho thấy nhu cầu cấp thiết phải xây dựng một hệ thống phần mềm hỗ trợ tin học hóa quy trình.

### 1.2. Giới thiệu bài toán
Xuất phát từ nhu cầu thực tế, đề tài hướng đến việc phân tích và thiết kế một website "Trợ lý CTSV", đóng vai trò là nền tảng quản lý tập trung nối liền luồng công việc từ lúc tiếp nhận văn bản (eOffice) đến khi phân công và hoàn tất đánh giá. 
Hệ thống phục vụ hai nhóm đối tượng chính:
1. **Trợ lý CTSV (Admin):** Nắm quyền điều phối, tạo công việc/sự kiện, gửi email thông báo, quản lý file đính kèm và theo dõi tiến độ tổng thể.
2. **Giáo viên chủ nhiệm (GVCN):** Nhận thông báo tự động, theo dõi danh sách công việc của lớp và phối hợp đôn đốc sinh viên tham gia sự kiện.

### 1.3. Mục tiêu đề tài
Đề tài tập trung vào quá trình phân tích và thiết kế hệ thống theo phương pháp luận chuẩn, chuyển hóa bài toán nghiệp vụ thực tế thành các mô hình hệ thống nhất quán. Cụ thể:
- Mô hình hóa các yêu cầu thông qua sơ đồ Use Case, DFD (Luồng dữ liệu).
- Phân tích và thiết kế cơ sở dữ liệu quan hệ chặt chẽ.
- Xây dựng giao diện hướng người dùng (Dashboard, Workspace soạn thảo).
- Rèn luyện năng lực ứng dụng công nghệ (React, Node.js, PostgreSQL) vào bài toán quản lý thực tế.

### 1.4. Phạm vi đề tài
Do giới hạn thời gian, hệ thống tập trung vào các chức năng cốt lõi:
- Tích hợp đồng bộ danh sách Sinh viên và Lớp học qua API của trường (DLU Proxy).
- Quản lý công việc: Tạo mới (kế thừa dữ liệu eOffice), đính kèm file, thiết lập deadline và ưu tiên.
- Quản lý phân công: Gán sinh viên vào các sự kiện để điểm danh.
- Tự động hóa: Gửi email nhắc nhở GVCN và lưu lịch sử tương tác.
Đề tài không đi sâu vào việc xây dựng lại toàn bộ hệ thống eOffice hay tích hợp cổng thanh toán học phí.

---

## CHƯƠNG 2: XÁC ĐỊNH VÀ MÔ HÌNH HÓA YÊU CẦU PHẦN MỀM

### 2.1. Phân loại yêu cầu nghiệp vụ
Các yêu cầu được chia thành 4 nhóm tác vụ cơ bản:
1. **Lưu trữ:** Tạo công việc mới, Đính kèm tài liệu, Phân công sinh viên, Cập nhật trạng thái công việc (Đã soạn, Đã gửi, Hoàn thành).
2. **Tra cứu:** Tìm kiếm công việc, Xem chi tiết công việc, Lọc danh sách sinh viên theo lớp.
3. **Tính toán:** Thống kê tỷ lệ công việc (Đang xử lý, Quá hạn), Tính toán số lượng sinh viên tham gia sự kiện.
4. **Kết xuất:** Xuất báo cáo danh sách sinh viên tham gia (Excel/PDF), Hiển thị Dashboard.

### 2.2. Đặc tả các Use Case cốt lõi

**Bảng: Đặc tả Use Case "Soạn và Gửi Công việc (Email)"**
- **Tác nhân:** Trợ lý CTSV
- **Mô tả:** Trợ lý CTSV tạo một công việc mới từ văn bản eOffice hoặc tạo thủ công, đính kèm file và gửi email thông báo cho GVCN.
- **Luồng chính:**
  1. Trợ lý chọn "Soạn công việc mới".
  2. Hệ thống hiển thị form nhập liệu (2 cột).
  3. Trợ lý nhập tiêu đề, nội dung, deadline, chọn file đính kèm.
  4. Trợ lý chọn danh sách người nhận (GVCN các lớp).
  5. Trợ lý nhấn "Lưu & Gửi Email".
  6. Hệ thống tạo bản ghi công việc, lưu file, tạo lịch sử gửi email và cập nhật trạng thái thành "Đã gửi".

**Bảng: Đặc tả Use Case "Phân công Sinh viên vào Sự kiện"**
- **Tác nhân:** Trợ lý CTSV
- **Mô tả:** Trợ lý thêm hàng loạt sinh viên của một lớp vào một công việc/chiến dịch để theo dõi.
- **Luồng chính:**
  1. Trợ lý mở chi tiết một công việc loại "Chiến dịch phân công".
  2. Hệ thống hiển thị danh sách sinh viên các lớp (được đồng bộ từ DLU API).
  3. Trợ lý chọn các sinh viên cần tham gia và nhấn "Phân công".
  4. Hệ thống ghi nhận trạng thái "Được phân công" cho từng sinh viên.

---

## CHƯƠNG 3: THIẾT KẾ HỆ THỐNG

### 3.1. Kiến trúc hệ thống
Hệ thống áp dụng kiến trúc **Client-Server** với 3 tầng phân biệt:
- **Tầng Trình bày (Frontend):** Ứng dụng Single Page Application (SPA) xây dựng bằng ReactJS, Vite, Ant Design. Đảm nhận hiển thị giao diện Workspace, Dashboard.
- **Tầng Xử lý nghiệp vụ (Backend):** Máy chủ Node.js (Express), xử lý logic tạo công việc, upload file (Multer), gửi email và giao tiếp với API bên ngoài (DLU Proxy).
- **Tầng Truy xuất dữ liệu (Database):** Hệ quản trị CSDL PostgreSQL (Supabase), lưu trữ dữ liệu bền vững.

---

## CHƯƠNG 4: THIẾT KẾ DỮ LIỆU

Hệ thống sử dụng cơ sở dữ liệu quan hệ PostgreSQL. Dựa trên phân tích đối tượng, cấu trúc dữ liệu gồm 7 bảng cốt lõi:

### 4.1. Danh sách các bảng dữ liệu
1. **classes:** Quản lý thông tin Lớp học và mã GVCN phụ trách.
2. **teachers:** Lưu trữ thông tin Giáo viên chủ nhiệm (Họ tên, Email, SĐT).
3. **students:** Chứa danh sách sinh viên được đồng bộ từ API DLU Proxy.
4. **tasks:** Bảng trung tâm lưu trữ các Công việc, chiến dịch, trạng thái, deadline.
5. **task_attachments:** Lưu trữ thông tin file đính kèm (PDF, Word) hoặc link Google Drive của công việc.
6. **task_recipients:** Danh sách những người nhận email (GVCN) của một công việc cụ thể.
7. **task_assignments:** Bảng trung gian theo dõi tiến độ tham gia của từng sinh viên trong một chiến dịch (Điểm danh).
8. **email_reminders:** Ghi lại lịch sử hệ thống đã gửi email thông báo/nhắc nhở.

### 4.2. Mô tả một số bảng quan trọng

**Bảng TASKS (Công việc)**
- `id` (INT, PK): Mã định danh công việc.
- `title` (VARCHAR): Tiêu đề (Sử dụng làm Subject Email).
- `content` (TEXT): Nội dung chi tiết.
- `task_type` (VARCHAR): Loại việc (ThongBaoDon, ChienDichPhanCong).
- `ref_doc_number` (VARCHAR): Số đến/đi tham chiếu từ eOffice.
- `status` (VARCHAR): Trạng thái (Mới tạo, Đã soạn, Đã gửi, Hoàn thành).
- `deadline` (DATETIME): Thời hạn xử lý.

**Bảng TASK_ASSIGNMENTS (Phân công sinh viên)**
- `id` (INT, PK): Mã phân công.
- `task_id` (INT, FK): Trỏ tới bảng Tasks.
- `student_id` (VARCHAR, FK): Mã số sinh viên.
- `status` (VARCHAR): Trạng thái (Được phân công, Đã xác nhận, Đã tham gia, Vắng).

---

## CHƯƠNG 5: THIẾT KẾ MÀN HÌNH

Hệ thống được thiết kế hướng tới sự tập trung, loại bỏ cấu trúc Sidebar truyền thống để sử dụng Top-Navigation, giúp tối ưu hóa không gian hiển thị (lên đến 1600px cho vùng làm việc).

### 5.1. Danh sách các màn hình chính
1. **Màn hình Dashboard (Trang chủ):** Hiển thị số liệu tổng quan, biểu đồ thống kê các công việc (Sắp tới hạn, Đã hoàn thành).
2. **Màn hình Quản lý Sinh viên:** Lưới danh sách (DataGrid) hiển thị sinh viên, hỗ trợ lọc theo lớp và đồng bộ từ API.
3. **Workspace Quản lý Công việc:** Không gian làm việc thường trực. Nơi liệt kê các công việc theo trạng thái.
4. **Màn hình Soạn Công việc (Task Compose):** Chia 2 cột. Cột trái thiết lập nguồn gốc, loại việc, người nhận. Cột phải là trình soạn thảo văn bản (EmailEditor) và khu vực kéo thả File đính kèm.
5. **Drawer Chi tiết Công việc:** Ngăn kéo trượt từ phải sang, cho phép xem nhanh thông tin, lịch sử đã gửi email và tải file đính kèm.

---

## CHƯƠNG 6: CÀI ĐẶT VÀ THỬ NGHIỆM

### 6.1. Môi trường triển khai dự kiến
- **Ngôn ngữ & Framework:** JavaScript/TypeScript, ReactJS, Node.js (Express).
- **Giao diện tương tác:** Ant Design (UI Framework), Recharts.
- **Lưu trữ CSDL:** PostgreSQL (Triển khai trên nền tảng Supabase).
- **Môi trường Code:** Visual Studio Code, quản lý phiên bản qua Git/GitHub.

### 6.2. Đánh giá kết quả cài đặt
- Hệ thống đã hiện thực hóa thành công luồng xử lý phân công và gửi thông báo, thay thế hoàn toàn được phương thức gửi mail và dùng Google Sheets rời rạc.
- Kiến trúc SPA giúp việc chuyển đổi giữa màn hình Soạn công việc và màn hình khác mà không bị mất dữ liệu nháp.
- Tính năng đồng bộ Sinh viên hoạt động ổn định thông qua việc bóc tách và tích hợp API DLU Proxy.

---

## CHƯƠNG 7: NHẬN XÉT VÀ KẾT LUẬN

### 7.1. Kết luận
Đề tài "Xây dựng website số hóa quy trình làm việc của Trợ lý CTSV" đã bám sát và giải quyết trực tiếp những điểm nghẽn trong khâu quản lý thủ công hiện tại. Nhóm đã áp dụng thành công các kiến thức phân tích thiết kế hệ thống, từ việc mô hình hóa yêu cầu, xây dựng CSDL quan hệ chặt chẽ đến việc lập trình một hệ thống web hiện đại. Việc chuyển đổi khái niệm "Tạo công việc" thành "Soạn và Gửi Email quản lý" là một thiết kế mang tính thực tiễn cao, đáp ứng đúng thói quen của người dùng.

### 7.2. Hướng phát triển
Do giới hạn thời gian thực hiện, hệ thống có thể tiếp tục hoàn thiện trong tương lai với các tính năng:
- Kết nối SMTP/Gmail API thật để email hệ thống trực tiếp đi tới hộp thư của GVCN.
- Ứng dụng Trí tuệ nhân tạo (AI) / LLM để tự động sinh nội dung email nhắc nhở từ văn bản gốc của eOffice.
- Triển khai thuật toán OCR bóc tách văn bản scan PDF đầu vào thành dữ liệu text tự động.
- Xây dựng thêm phân hệ cho Sinh viên đăng nhập để trực tiếp xem điểm rèn luyện và lịch sự kiện.

---
*(Tài liệu này được biên soạn dựa trên mẫu Báo cáo Đồ án chuyên ngành chuẩn của Khoa CNTT - Đại học Đà Lạt)*
