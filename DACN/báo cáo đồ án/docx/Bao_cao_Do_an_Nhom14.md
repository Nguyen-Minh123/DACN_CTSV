---
marp: true
theme: default
paginate: true
header: 'Báo cáo Đồ án Chuyên ngành'
footer: 'Trợ lý Công tác Sinh viên (Nhóm 14)'
style: |
  section {
    background-color: #f4f7fb;
    font-family: 'Segoe UI', 'Inter', sans-serif;
  }
  h1, h2 {
    color: #237804;
  }
  th {
    background-color: #237804;
    color: white;
  }
---

# Xây dựng website số hóa quy trình làm việc của Trợ lý

**Sinh viên thực hiện:**
1. Trần Gia Huy - 2312637 (2312637@dlu.edu.vn)
2. Trần Quốc Khánh - 2312646 (2312646@dlu.edu.vn)
3. Nguyễn Nhất Minh - 2312690 (2312690@dlu.edu.vn)

**Giảng viên hướng dẫn:** KS. Nguyễn Trọng Hiếu

---

## ĐẶT VẤN ĐỀ & KHẢO SÁT THỰC TRẠNG

| Quy trình | Thực trạng Quản lý Thủ công | Hậu quả / Nút thắt |
|---|---|---|
| Tiếp nhận văn bản | Xử lý từ eOffice, lưu trữ file trên thư mục local rải rác | Rời rạc, khó tìm kiếm và tra cứu lại văn bản cũ |
| Thông báo việc | Gửi mail, thông báo qua Zalo/Messenger thủ công | Trôi tin nhắn, thiếu đồng bộ, mất thời gian soạn lại |
| Phân công & Đăng ký | Dùng Google Sheets/Forms để phân công GVCN và sinh viên | Dễ bị ghi đè, khó theo dõi tiến độ, bảo mật kém |
| Theo dõi tiến độ | Trợ lý CTSV phải tự nhớ deadline để nhắc nhở | Dễ sót việc, chậm trễ tiến độ hoạt động |

---

## GIẢI PHÁP ĐỀ XUẤT

Xây dựng một website duy nhất số hóa toàn bộ quy trình làm việc của Trợ lý CTSV:

- **Đồng bộ thông tin:** Tích hợp lấy dữ liệu sinh viên/lớp trực tiếp từ API của trường.
- **Tiếp nhận & Tạo việc:** Chuyển đổi văn bản eOffice thành công việc (có gửi email tự động).
- **Quản lý tập trung:** Lưu trữ file đính kèm, phân công công việc trên một nền tảng.
- **Theo dõi tiến độ:** Tự động cảnh báo các công việc sắp/đã quá hạn.

---

## KIẾN TRÚC CÔNG NGHỆ (TECH STACK)

- **Frontend:**
  - ReactJS, Vite, TypeScript
  - UI Framework: Ant Design (Tối ưu trải nghiệm dạng Dashboard Admin)
  - Biểu đồ: Recharts
- **Backend:**
  - NodeJS với Express Framework
  - Multer xử lý Upload file
- **Database:**
  - PostgreSQL (Supabase / Neon)
- **Tích hợp:**
  - API Proxy DLU (Đồng bộ danh sách Sinh viên)

---

## PHÂN QUYỀN NGƯỜI DÙNG HỆ THỐNG

### 1. Trợ lý CTSV (Admin)
- Toàn quyền quản lý hệ thống.
- Đồng bộ dữ liệu Sinh viên, quản lý Lớp, phân công GVCN.
- Tạo mới công việc (từ eOffice hoặc thủ công), đính kèm file.
- Theo dõi tiến độ, gửi email thông báo và nhắc hạn tự động.
- Xem báo cáo tổng quan trên Dashboard.

### 2. Giáo viên chủ nhiệm (GVCN)
- Đối tượng chính nhận email thông báo công việc, sự kiện, chiến dịch.
- Truy cập form/link đính kèm để phản hồi, phân công sinh viên.

---

## ĐỐI TƯỢNG SỬ DỤNG & USER PERSONAS

**1. Trợ lý CTSV (Admin)**
- *Mục tiêu:* Nắm bắt nhanh văn bản eOffice, tạo việc và giao việc (gửi mail) cho GVCN nhanh chóng. Quản lý lưu trữ hồ sơ, file tập trung. Theo dõi thống kê công việc trơn tru.

**2. Giáo viên Chủ nhiệm (GVCN)**
- *Mục tiêu:* Nhận thông báo công việc kịp thời, rõ ràng (deadline, trích yếu, file đính kèm). Dễ dàng nắm bắt yêu cầu để phổ biến lại cho sinh viên lớp mình phụ trách.

---

## LUỒNG NGHIỆP VỤ CỐT LÕI (USER FLOW)

1. **Tiếp nhận:** Văn bản eOffice chuyển tới hệ thống.
2. **Soạn & Thông báo:** Trợ lý CTSV tạo công việc mới (có AI hỗ trợ gợi ý trích yếu) -> Đính kèm file -> Chọn GVCN nhận tin.
3. **Gửi Email:** Hệ thống tự động gửi email thông báo công việc, sự kiện đến GVCN. Ghi nhận log lịch sử gửi.
4. **Phân công & Đăng ký:** GVCN/Sinh viên truy cập link/tài liệu đính kèm để thực hiện đăng ký sự kiện hoặc khai báo thông tin.
5. **Theo dõi:** Hệ thống thống kê Trạng thái (Mới, Đang xử lý, Quá hạn...) và tự động nhắc nhở (Remind) nếu sắp tới Deadline.

---

## BẢNG PHÂN RÃ CHỨC NĂNG HỆ THỐNG

Dự án được phân rã thành 4 nhóm chức năng (Module) chính:

**1. Phân hệ Quản lý Tài nguyên (Core Data):**
Đồng bộ Sinh viên (API DLU), quản lý Lớp học & phân công Giáo viên chủ nhiệm.

**2. Phân hệ Quản lý Công việc & Sự kiện:**
Tiếp nhận (eOffice/Thủ công), soạn nội dung, gán deadline, đính kèm file và chọn người nhận.

**3. Phân hệ Theo dõi & Tự động hóa:**
Giám sát trạng thái (Nháp -> Đã gửi -> Hoàn thành), nhắc việc tự động qua email, xem lịch sử gửi.

**4. Phân hệ Thống kê (Dashboard):**
Trực quan hóa tiến độ công việc (Recharts), thống kê số lượng và trích xuất báo cáo.

---

## THIẾT KẾ CƠ SỞ DỮ LIỆU

Dự án sử dụng cơ sở dữ liệu quan hệ PostgreSQL với 7 bảng (Table) cốt lõi:

- **classes:** Quản lý thông tin Lớp học và mã GVCN.
- **teachers:** Lưu trữ thông tin Giáo viên chủ nhiệm (Email, SĐT).
- **students:** Lưu trữ sinh viên được đồng bộ từ API nhà trường.
- **tasks:** Trung tâm của hệ thống, lưu các công việc, trạng thái, deadline.
- **task_attachments:** Lưu trữ các file PDF, Word, Excel hoặc link Google Drive đính kèm công việc.
- **task_recipients:** Danh sách người nhận email của từng công việc.
- **email_reminders:** Lịch sử các lần hệ thống gửi email thông báo.

---

## CÁC CHỨC NĂNG HỆ THỐNG CHÍNH

- **Dashboard Thống kê:** Trực quan hóa số lượng công việc (Đang xử lý, Sắp tới hạn, Đã quá hạn) bằng biểu đồ.
- **Đồng bộ Dữ liệu (API DLU):** Kéo danh sách sinh viên tự động từ hệ thống trường, không cần nhập tay.
- **Quản lý Lớp & GVCN:** Phân công GVCN cho các lớp.
- **Quản lý Công việc & Sự kiện:** 
  - Soạn thảo email/công việc từ văn bản eOffice.
  - Tải lên (Upload) file đính kèm.
- **Gửi Email & Nhắc lịch:** 
  - Quản lý danh sách gửi thư linh hoạt.
  - Lịch sử gửi, trạng thái đọc/phản hồi.

---

## PHÂN CÔNG CÔNG VIỆC & TIẾN ĐỘ HIỆN TẠI

| Thành viên | Nhiệm vụ chính | Trạng thái |
|---|---|---|
| **Trần Gia Huy** | Khảo sát quy trình Trợ lý CTSV. Thiết kế Database, xây dựng Backend, API đồng bộ DLU. | **Đang thực hiện** |
| **Trần Quốc Khánh** | Thiết kế UI/UX, phát triển Frontend (React, Ant Design), QL Sinh viên, Lớp học, Dashboard. | **Đang thực hiện** |
| **Nguyễn Nhất Minh** | Xây dựng luồng Soạn thảo Email, Upload File, Tích hợp API gửi Mail, kiểm thử và báo cáo. | **Mới bắt đầu** |

---

## ĐÁNH GIÁ KẾT QUẢ & HƯỚNG PHÁT TRIỂN

**KẾT QUẢ ĐẠT ĐƯỢC:**
- Hoàn thiện luồng đồng bộ danh sách sinh viên qua API của trường.
- Xây dựng thành công UI quản lý Công việc và hệ thống File đính kèm.
- Chuẩn hóa CSDL và liên kết dữ liệu giữa Lớp - GVCN - Sinh viên.

**HƯỚNG PHÁT TRIỂN TƯƠNG LAI:**
- Tích hợp gửi Email thực tế qua SMTP / Gmail API.
- Cập nhật chức năng Phân công chiến dịch sự kiện chi tiết.
- Mở rộng chức năng OCR tự động đọc văn bản PDF từ eOffice.
- Triển khai (Deploy) dự án lên Cloud.

---

## TỔNG KẾT KẾT QUẢ ĐÃ HOÀN THÀNH

- **Khảo sát & Phân tích:** Nắm bắt chính xác quy trình rời rạc hiện tại của Trợ lý CTSV.
- **Hệ thống hóa:** Chuẩn hóa quy trình tạo việc thành luồng Soạn & Gửi Email khép kín.
- **Cơ sở dữ liệu:** Thiết kế thành công 7 thực thể trên PostgreSQL.
- **Giao diện & Chức năng:**
  - Hoàn thiện Dashboard trực quan.
  - Tính năng kéo thả, upload file đính kèm công việc.
  - Tích hợp 1-click chọn danh sách nhận thông báo theo Lớp.
  - Quản lý Sinh viên / GVCN đồng bộ, hiện đại.

---

# CẢM ƠN ĐÃ LẮNG NGHE!

**Q&A**

Xin mời Quý Thầy Cô và các bạn đặt câu hỏi thảo luận.
