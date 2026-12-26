# MÃ NGUỒN DỰ PHÒNG MERMAID.LIVE CHO TOÀN BỘ 23 SƠ ĐỒ BÁO CÁO DACN_CTSV

> **Mục đích:** Tệp này lưu trữ toàn bộ mã nguồn sơ đồ tương thích 100% với **https://mermaid.live**, phòng trường hợp mất ảnh gốc hoặc cần chỉnh sửa lại chữ/nút rồi xuất lại ảnh PNG/SVG độ phân giải cao.
>
> **Đã cấu hình sẵn giao diện in ấn báo cáo:** Mọi khối mã dưới đây đều tích hợp dòng `%%{init: ...}%%` ép **nền trắng (`#ffffff`) – khung đen (`#000000`) – chữ đen (`#000000`) – đường nối đen (`#000000`)**, không chứa emoji gây lỗi font.

## Hướng dẫn 3 bước xuất lại hình ảnh trên Mermaid.live
1. Mở trình duyệt truy cập **https://mermaid.live**.
2. Sao chép toàn bộ nội dung bên trong cặp thẻ ` ```mermaid ... ``` ` của hình cần lấy (bao gồm cả dòng đầu tiên `%%{init:...}%%`) và dán đè vào ô **Code** bên trái.
3. Nhấn mục **Actions** (góc dưới bên trái hoặc góc trên bên phải) → chọn **PNG** (chọn kích thước `width: 2400px`) hoặc **SVG** để tải ảnh sắc nét về chèn vào Word.

---

## Bảng tra cứu nhanh 23 sơ đồ trong báo cáo `DACN_CTSV_final`

| STT | Mã hình | Tên hình trong báo cáo | Chương / Mục | Trang báo cáo (Trang PDF) | Tệp ảnh PNG đi kèm |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Hình 2.1** | Sơ đồ Use case tổng quát của hệ thống | Mục 2.3.1. Sơ đồ Use case | Trang 7 (Trang 13 / 56) | `images/Hinh_2_01_UseCase_TongQuat.png` |
| 2 | **Hình 2.2** | Sơ đồ Use case phân hệ Quản lý dữ liệu đào tạo | Mục 2.3.1. Sơ đồ Use case | Trang 7 (Trang 13 / 56) | `images/Hinh_2_02_UseCase_DuLieuDaoTao.png` |
| 3 | **Hình 2.3** | Sơ đồ Use case phân hệ Quản lý công việc và Tích hợp eOffice | Mục 2.3.1. Sơ đồ Use case | Trang 7 (Trang 13 / 56) | `images/Hinh_2_03_UseCase_CongViec_eOffice.png` |
| 4 | **Hình 2.4** | Sơ đồ Use case phân hệ Phân công sinh viên, Gửi email và Báo cáo thống kê | Mục 2.3.1. Sơ đồ Use case | Trang 7 – 8 (Trang 13 – 14 / 56) | `images/Hinh_2_04_UseCase_PhanCong_Email_BaoCao.png` |
| 5 | **Hình 2.5** | Sơ đồ luồng dữ liệu - Đăng nhập hệ thống | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 17 (Trang 23 / 56) | `images/Hinh_2_05_DFD_DangNhap.png` |
| 6 | **Hình 2.6** | Sơ đồ luồng dữ liệu - Đồng bộ sinh viên theo lớp từ DLU Proxy | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 17 (Trang 23 / 56) | `images/Hinh_2_06_DFD_DongBoSinhVien_DLU.png` |
| 7 | **Hình 2.7** | Sơ đồ luồng dữ liệu - Quản lý Giảng viên chủ nhiệm và Lớp học | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 18 (Trang 24 / 56) | `images/Hinh_2_07_DFD_QuanLy_GVCN_Lop.png` |
| 8 | **Hình 2.8** | Sơ đồ luồng dữ liệu - Tiếp nhận văn bản eOffice và đồng bộ file | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 18 (Trang 24 / 56) | `images/Hinh_2_08_DFD_TiepNhan_eOffice.png` |
| 9 | **Hình 2.9** | Sơ đồ luồng dữ liệu - Chuyển đổi văn bản eOffice thành công việc | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 18 (Trang 24 / 56) | `images/Hinh_2_09_DFD_ChuyenDoi_eOffice_Task.png` |
| 10 | **Hình 2.10** | Sơ đồ luồng dữ liệu - Soạn thảo và tự động lưu nháp công việc đa tab | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 19 (Trang 25 / 56) | `images/Hinh_2_10_DFD_SoanThao_DaTab.png` |
| 11 | **Hình 2.11** | Sơ đồ luồng dữ liệu - Trợ lý AI đọc file và biên soạn email | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 19 (Trang 25 / 56) | `images/Hinh_2_11_DFD_TroLyAI_SoanEmail.png` |
| 12 | **Hình 2.12** | Sơ đồ luồng dữ liệu - Phân công sinh viên và bảo lưu lựa chọn | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 19 (Trang 25 / 56) | `images/Hinh_2_12_DFD_PhanCong_SinhVien.png` |
| 13 | **Hình 2.13** | Sơ đồ luồng dữ liệu - Gửi email công việc kèm danh sách phân công | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 19 – 20 (Trang 25 – 26 / 56) | `images/Hinh_2_13_DFD_GuiEmail_PhanCong.png` |
| 14 | **Hình 2.14** | Sơ đồ luồng dữ liệu - Tự động quét và gửi email nhắc việc trước hạn (Cron) | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 20 (Trang 26 / 56) | `images/Hinh_2_14_DFD_Cron_NhacViec.png` |
| 15 | **Hình 2.15** | Sơ đồ luồng dữ liệu - Tra cứu và quản lý tủ hồ sơ tệp đính kèm | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 20 (Trang 26 / 56) | `images/Hinh_2_15_DFD_TuHoSo_DinhKem.png` |
| 16 | **Hình 2.16** | Sơ đồ luồng dữ liệu - Thống kê báo cáo KPI và xuất file Excel | Mục 2.3.3. Sơ đồ luồng dữ liệu | Trang 21 (Trang 27 / 56) | `images/Hinh_2_16_DFD_BaoCao_KPI_Excel.png` |
| 17 | **Hình 2.17** | Sơ đồ tuần tự - Tiếp nhận và chuyển đổi văn bản eOffice thành công việc | Mục 2.3.4. Sơ đồ tuần tự | Trang 21 (Trang 27 / 56) | `images/Hinh_2_17_Seq_eOffice_CreateTask.png` |
| 18 | **Hình 2.18** | Sơ đồ tuần tự - Soạn thảo công việc, trợ lý AI và gửi email thông báo | Mục 2.3.4. Sơ đồ tuần tự | Trang 21 – 22 (Trang 27 – 28 / 56) | `images/Hinh_2_18_Seq_SoanThao_AI_GuiMail.png` |
| 19 | **Hình 2.19** | Sơ đồ tuần tự - Tự động quét và phát hành email nhắc việc trước hạn (Cron Job) | Mục 2.3.4. Sơ đồ tuần tự | Trang 22 (Trang 28 / 56) | `images/Hinh_2_19_Seq_Cron_NhacViec.png` |
| 20 | **Hình 3.1** | Kiến trúc phân lớp ba tầng và tích hợp dịch vụ ngoài của hệ thống | Mục 3.1. Kiến trúc hệ thống | Trang 22 (Trang 28 / 56) | `images/Hinh_3_01_KienTruc_HeThong.png` |
| 21 | **Hình 3.2** | Sơ đồ lớp mức phân tích (Analysis Class Diagram) | Mục 3.2. Mô tả các thành phần trong hệ thống | Trang 25 (Trang 31 / 56) | `images/Hinh_3_02_SoDo_Lop_PhanTich.png` |
| 22 | **Hình 4.1** | Sơ đồ logic hoàn chỉnh (Mô hình dữ liệu quan hệ) | Mục 4.1. Sơ đồ logic | Trang 27 (Trang 33 / 56) | `images/Hinh_4_01_SoDo_Logic_ERD.png` |
| 23 | **Hình 5.1** | Sơ đồ liên kết màn hình và luồng điều hướng của hệ thống | Mục 5.1. Sơ đồ liên kết màn hình | Trang 37 (Trang 43 / 56) | `images/Hinh_5_01_LienKet_ManHinh.png` |

---

# PHẦN A. MÃ MERMAID.LIVE CỦA 23 SƠ ĐỒ CHÍNH THỨC TRONG BÁO CÁO

## Hình 2.1. Sơ đồ Use case tổng quát của hệ thống
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.1. Sơ đồ Use case — **Trang 7** (*Trang 13 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.1: SƠ ĐỒ USE CASE TỔNG QUÁT CỦA HỆ THỐNG]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_01_UseCase_TongQuat.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    Admin["Tác nhân: Quản trị viên (admin)"]
    Staff["Tác nhân: Trợ lý CTSV (staff)"]
    Admin -- "Kế thừa quyền" --> Staff

    subgraph SYS["HỆ THỐNG TRỢ LÝ CÔNG TÁC SINH VIÊN"]
        direction TB
        UC0(["Quản lý Tài khoản & Phân quyền"])
        UC1(["Quản lý Dữ liệu Đào tạo & Cài đặt Cá nhân"])
        UC2(["Tiếp nhận eOffice, Học kỳ & Soạn thảo Đa tab"])
        UC3(["Phân công Sinh viên & Trợ lý AI Gemini"])
        UC4(["Gửi Email Hybrid, Đồng bộ Lịch & Báo cáo KPI"])
    end

    DLU["Hệ thống ngoài: Cổng DLU Proxy"]
    EOF["Hệ thống ngoài: eOffice Trường"]
    SUPA["Hệ thống ngoài: Supabase Storage"]
    AI["Hệ thống ngoài: Google Gemini AI"]
    MAIL["Hệ thống ngoài: Gmail API / SMTP & Google Calendar"]

    Admin --- UC0
    Staff --- UC1
    Staff --- UC2
    Staff --- UC3
    Staff --- UC4

    UC1 --- DLU
    UC2 --- EOF
    UC2 --- SUPA
    UC3 --- AI
    UC4 --- MAIL
```

## Hình 2.2. Sơ đồ Use case phân hệ Quản lý dữ liệu đào tạo
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.1. Sơ đồ Use case — **Trang 7** (*Trang 13 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.2: SƠ ĐỒ USE CASE PHÂN HỆ QUẢN LÝ DỮ LIỆU ĐÀO TẠO]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_02_UseCase_DuLieuDaoTao.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    Admin["Tác nhân: Quản trị viên (admin)"]
    Staff["Tác nhân: Trợ lý CTSV (staff)"]
    Admin -- "Kế thừa" --> Staff
    DLU["Hệ thống ngoài: Cổng DLU Proxy API"]

    subgraph SUB1["PHÂN HỆ TÀI KHOẢN & QUẢN LÝ DỮ LIỆU ĐÀO TẠO"]
        direction TB
        UC_User(["Quản lý Tài khoản (admin / staff)"])
        UC_Login(["Đăng nhập JWT & Đổi mật khẩu"])
        UC_Cfg(["Cấu hình Google OAuth & SMTP Cá nhân"])
        UC_Sync(["Đồng bộ Sinh viên theo Lớp từ DLU"])
        UC_Norm(["Chuẩn hóa CTĐT & Giữ Email/SĐT CTSV"])
        UC_View(["Tra cứu & Lọc Danh sách Sinh viên"])
        UC_Hist(["Xem Hồ sơ Lịch sử Phân công SV"])
        UC_Edit(["Cập nhật Email / SĐT Sinh viên"])
        UC_Cls(["Quản lý Lớp học & Hòm thư Lớp"])
        UC_Assign(["Gán GVCN cho Lớp"])
        UC_Tch(["Quản lý Danh bạ GVCN (Gỡ / Khôi phục)"])

        UC_Sync -. "«include»" .-> UC_Norm
        UC_Hist -. "«extend»" .-> UC_View
    end

    Admin --- UC_User
    Staff --- UC_Login
    Staff --- UC_Cfg
    Staff --- UC_Sync
    Staff --- UC_View
    Staff --- UC_Edit
    Staff --- UC_Cls
    Staff --- UC_Assign
    Staff --- UC_Tch
    UC_Sync --- DLU
```

## Hình 2.3. Sơ đồ Use case phân hệ Quản lý công việc và Tích hợp eOffice
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.1. Sơ đồ Use case — **Trang 7** (*Trang 13 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.3: SƠ ĐỒ USE CASE PHÂN HỆ QUẢN LÝ CÔNG VIỆC VÀ TÍCH HỢP EOFFICE]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_03_UseCase_CongViec_eOffice.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    Staff["Tác nhân: Trợ lý CTSV (admin / staff)"]
    EOF["Hệ thống ngoài: eOffice Trường"]
    SUPA["Hệ thống ngoài: Supabase Cloud Storage"]

    subgraph SUB2["PHÂN HỆ QUẢN LÝ CÔNG VIỆC, HỌC KỲ & TÍCH HỢP EOFFICE"]
        direction TB
        UC_List(["Duyệt & Lọc Văn bản Chỉ đạo eOffice"])
        UC_Rel(["Xem Công việc Liên quan & Lịch sử"])
        UC_Conv(["Chuyển đổi 1-click thành Công việc (Đa task con)"])
        UC_Hash(["Tải Tệp & Băm SHA-256 Chống trùng"])
        UC_WS(["Soạn thảo Đa tab trên Workspace (IDE)"])
        UC_Auto(["Tự động Lưu nháp khi Chuyển / Đóng tab"])
        UC_Sem(["Quản lý Danh mục Học kỳ (HK1/HK2/HK3)"])
        UC_Att(["Đính kèm Tệp Cloud & Liên kết Google Drive"])
        UC_Flt(["Lọc Đa tiêu chí & Sắp đến hạn (3 ngày)"])
        UC_Sts(["Đổi Trạng thái Công việc (Kết thúc / Mở lại)"])

        UC_Rel -. "«extend»" .-> UC_List
        UC_Conv -. "«include»" .-> UC_Hash
        UC_WS -. "«include»" .-> UC_Auto
    end

    Staff --- UC_List
    Staff --- UC_Conv
    Staff --- UC_WS
    Staff --- UC_Sem
    Staff --- UC_Att
    Staff --- UC_Flt
    Staff --- UC_Sts
    UC_List --- EOF
    UC_Conv --- EOF
    UC_Hash --- SUPA
    UC_Att --- SUPA
```

## Hình 2.4. Sơ đồ Use case phân hệ Phân công sinh viên, Gửi email và Báo cáo thống kê
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.1. Sơ đồ Use case — **Trang 7 – 8** (*Trang 13 – 14 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.4: SƠ ĐỒ USE CASE PHÂN HỆ PHÂN CÔNG SINH VIÊN, GỬI EMAIL VÀ BÁO CÁO THỐNG KÊ]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_04_UseCase_PhanCong_Email_BaoCao.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    Staff["Tác nhân: Trợ lý CTSV (admin / staff)"]
    Cron["Tác nhân: Bộ lập lịch Cron (cron-job.org / node-cron)"]
    AI["Hệ thống ngoài: Google Gemini AI"]
    MAIL["Hệ thống ngoài: Gmail API / SMTP & Google Calendar"]

    subgraph SUB3["PHÂN HỆ PHÂN CÔNG SINH VIÊN, AI, EMAIL & BÁO CÁO"]
        direction TB
        UC_AI(["AI Soạn dự thảo Email từ Văn bản / Ảnh Scan"])
        UC_Asg(["Huy động & Phân công Sinh viên theo Lớp"])
        UC_Type(["Tự chuyển loại Chiến dịch khi Lưu / Gửi"])
        UC_Send(["Phát hành Email Chính thức (Tách nhóm To / Cc)"])
        UC_25M(["Kiểm soát Trần 25MB & Đồng bộ Google Calendar"])
        UC_Emb(["Chèn Bảng SV HTML hoặc Tệp Excel (> 50 SV)"])
        UC_Bell(["Xem Chuông Thông báo & Dashboard KPI"])
        UC_Rep(["Thống kê Báo cáo theo Kỳ & Học kỳ (Recharts)"])
        UC_Xls(["Xuất Báo cáo Excel (SheetJS .xlsx)"])
        UC_Rem(["Tự động Quét & Gửi Email Nhắc trước hạn"])
        UC_Close(["Tự động Kết thúc Công việc Quá hạn"])

        UC_Asg -. "«include»" .-> UC_Type
        UC_Send -. "«include»" .-> UC_25M
        UC_Emb -. "«extend»" .-> UC_Send
        UC_Xls -. "«extend»" .-> UC_Rep
    end

    Staff --- UC_AI
    Staff --- UC_Asg
    Staff --- UC_Send
    Staff --- UC_Bell
    Staff --- UC_Rep
    UC_AI --- AI
    UC_Send --- MAIL
    UC_Rem --- MAIL
    Cron --- UC_Rem
    Cron --- UC_Close
```

## Hình 2.5. Sơ đồ luồng dữ liệu - Đăng nhập hệ thống
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 17** (*Trang 23 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.5: SƠ ĐỒ LUỒNG DỮ LIỆU - ĐĂNG NHẬP HỆ THỐNG]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_05_DFD_DangNhap.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Bộ đếm Rate-limit (≤ 8 lần/15p), đối chiếu băm Bcrypt, Payload JWT"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Username, Password" --> IN["Thiết bị nhập: Bàn phím, Chuột (Form /dang-nhap)"]
        IN -- "D1" --> P(["Xử lý Xác thực & Cấp phiên JWT"])
        P -- "D5: JWT Token (12h) + Role" --> OUT["Thiết bị xuất: Trình duyệt Web (LocalStorage)"]
        OUT -- "D6: Giao diện chính" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng users (username, password_hash, role)")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc hash & role)"| P
```

## Hình 2.6. Sơ đồ luồng dữ liệu - Đồng bộ sinh viên theo lớp từ DLU Proxy
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 17** (*Trang 23 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.6: SƠ ĐỒ LUỒNG DỮ LIỆU - ĐỒNG BỘ SINH VIÊN THEO LỚP TỪ DLU PROXY]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_06_DFD_DongBoSinhVien_DLU.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Tham số classId, Header X-API-KEY, mảng JSON SV từ DLU Proxy"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Chọn mã lớp" --> IN["Thiết bị nhập: Chuột, Bàn phím (/sinh-vien)"]
        IN -- "D1" --> P(["Xử lý Đồng bộ Sinh viên DLU"])
        P -- "D5: Kết quả & số lượng SV" --> OUT["Thiết bị xuất: Màn hình Bảng Sinh viên"]
        OUT -- "D6: Hiển thị danh sách mới" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — Cổng DLU Proxy API & PostgreSQL: Bảng classes, students")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc JSON SV từ DLU)"| P
    P -->|"D4 (UPSERT classes, students)"| DB
```

## Hình 2.7. Sơ đồ luồng dữ liệu - Quản lý Giảng viên chủ nhiệm và Lớp học
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 18** (*Trang 24 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.7: SƠ ĐỒ LUỒNG DỮ LIỆU - QUẢN LÝ GIẢNG VIÊN CHỦ NHIỆM VÀ LỚP HỌC]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_07_DFD_QuanLy_GVCN_Lop.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Đối tượng GVCN, mã lớp, kiểm tra trùng & khôi phục bản ghi gỡ mềm"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Thông tin GVCN & Lớp" --> IN["Thiết bị nhập: Bàn phím, Chuột (Modal Danh bạ)"]
        IN -- "D1" --> P(["Xử lý Danh bạ GVCN & Gán Lớp"])
        P -- "D5: Danh sách Lớp - GVCN" --> OUT["Thiết bị xuất: Màn hình Danh bạ & Lớp"]
        OUT -- "D6: Bảng GVCN cập nhật" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng teachers, classes (teacher_id)")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc teachers, classes)"| P
    P -->|"D4 (INSERT/UPDATE teachers & teacher_id)"| DB
```

## Hình 2.8. Sơ đồ luồng dữ liệu - Tiếp nhận văn bản eOffice và đồng bộ file
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 18** (*Trang 24 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.8: SƠ ĐỒ LUỒNG DỮ LIỆU - TIẾP NHẬN VĂN BẢN EOFFICE VÀ ĐỒNG BỘ FILE]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_08_DFD_TiepNhan_eOffice.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Danh sách công văn từ Adapter, bảng Map đếm số việc liên quan"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Mở /eoffice & lọc không dấu" --> IN["Thiết bị nhập: Chuột, Bàn phím (Bộ lọc /eoffice)"]
        IN -- "D1" --> P(["Xử lý Duyệt & Đồng bộ eOffice"])
        P -- "D5: Danh sách công văn & tệp" --> OUT["Thiết bị xuất: Màn hình Cây tháng & Drawer"]
        OUT -- "D6: Hiển thị công văn đến" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — eOffice API (Mock/HTTP), Bảng tasks, task_attachments & Supabase Storage")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc công văn & đếm tasks.eoffice_id)"| P
    P -->|"D4 (Đồng bộ bù tệp thiếu lên Storage)"| DB
```

## Hình 2.9. Sơ đồ luồng dữ liệu - Chuyển đổi văn bản eOffice thành công việc
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 18** (*Trang 24 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.9: SƠ ĐỒ LUỒNG DỮ LIỆU - CHUYỂN ĐỔI VĂN BẢN EOFFICE THÀNH CÔNG VIỆC]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_09_DFD_ChuyenDoi_eOffice_Task.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Trích yếu, số hiệu văn bản, Buffer tệp gốc & mã băm SHA-256"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Bấm 'Tạo công việc'" --> IN["Thiết bị nhập: Chuột (Drawer eOffice)"]
        IN -- "D1" --> P(["Xử lý Khởi tạo Công việc từ eOffice"])
        P -- "D5: taskId mới & trạng thái tải tệp" --> OUT["Thiết bị xuất: Màn hình Workspace Đa tab"]
        OUT -- "D6: Mở tab Soạn thảo công việc" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng tasks, task_attachments & Supabase Storage")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc tệp gốc & tra file_hash)"| P
    P -->|"D4 (INSERT tasks 'Nháp' & lưu tệp Cloud)"| DB
```

## Hình 2.10. Sơ đồ luồng dữ liệu - Soạn thảo và tự động lưu nháp công việc đa tab
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 19** (*Trang 25 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.10: SƠ ĐỒ LUỒNG DỮ LIỆU - SOẠN THẢO VÀ TỰ ĐỘNG LƯU NHÁP CÔNG VIỆC ĐA TAB]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_10_DFD_SoanThao_DaTab.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): State đa tab (≤ 8 tab), cờ dirty, biến chống trùng createdTaskIdRef"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Gõ nội dung & chuyển/đóng tab" --> IN["Thiết bị nhập: Bàn phím, Chuột (TipTap & Tabs)"]
        IN -- "D1" --> P(["Xử lý Workspace & Lưu nháp persistTask"])
        P -- "D5: Bản nháp đã đồng bộ" --> OUT["Thiết bị xuất: Thanh Tab IDE & Danh sách"]
        OUT -- "D6: Cập nhật tiêu đề tab" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng tasks, semesters, task_recipients, task_assignments")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc task, học kỳ, danh bạ)"| P
    P -->|"D4 (INSERT lần đầu / UPDATE các lần sau)"| DB
```

## Hình 2.11. Sơ đồ luồng dữ liệu - Trợ lý AI đọc file và biên soạn email
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 19** (*Trang 25 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.11: SƠ ĐỒ LUỒNG DỮ LIỆU - TRỢ LÝ AI ĐỌC FILE VÀ BIÊN SOẠN EMAIL]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_11_DFD_TroLyAI_SoanEmail.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Văn bản trích xuất (≤ 12.000 ký tự), Ảnh/Scan Base64 (≤ 15MB), System Prompt"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Chọn tệp trong Modal AI" --> IN["Thiết bị nhập: Chuột (attachment_ids)"]
        IN -- "D1" --> P(["Xử lý Trích xuất & Gọi Gemini AI"])
        P -- "D5: JSON {subject, body}" --> OUT["Thiết bị xuất: Trình soạn thảo TipTap"]
        OUT -- "D6: Đổ dự thảo để rà soát" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — Supabase Storage, Bảng task_attachments & Google Gemini API")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Tải buffer tệp & nhận phản hồi Gemini)"| P
```

## Hình 2.12. Sơ đồ luồng dữ liệu - Phân công sinh viên và bảo lưu lựa chọn
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 19** (*Trang 25 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.12: SƠ ĐỒ LUỒNG DỮ LIỆU - PHÂN CÔNG SINH VIÊN VÀ BẢO LƯU LỰA CHỌN]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_12_DFD_PhanCong_SinhVien.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Mảng khóa preserveSelectedRowKeys, ProseMirror Widget xem trước bảng SV"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Lọc nhiều lớp & tích chọn SV" --> IN["Thiết bị nhập: Chuột, Bàn phím (Khối Phân công)"]
        IN -- "D1" --> P(["Xử lý Phân công & Bảo lưu MSSV"])
        P -- "D5: Danh sách SV & số lượng/lớp" --> OUT["Thiết bị xuất: Màn hình Thẻ SV & Editor"]
        OUT -- "D6: Bảng xem trước trực quan" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng students, tasks, task_assignments")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Truy vấn hồ sơ SV theo lớp)"| P
    P -->|"D4 (Đồng bộ hàng loạt task_assignments)"| DB
```

## Hình 2.13. Sơ đồ luồng dữ liệu - Gửi email công việc kèm danh sách phân công
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 19 – 20** (*Trang 25 – 26 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.13: SƠ ĐỒ LUỒNG DỮ LIỆU - GỬI EMAIL CÔNG VIỆC KÈM DANH SÁCH PHÂN CÔNG]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_13_DFD_GuiEmail_PhanCong.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Hàng đợi MailQueue (concurrency=2), bảng HTML / Excel, kiểm tra ≤ 25MB"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Bấm nút 'Gửi' chính thức" --> IN["Thiết bị nhập: Chuột (Màn hình Soạn thảo)"]
        IN -- "D1" --> P(["Xử lý Hàng đợi Mail & Phát hành Hybrid"])
        P -- "D5: Thông điệp MIME & kết quả" --> OUT["Thiết bị xuất: Gmail API / SMTP & Web"]
        OUT -- "D6: Nhận email & đóng tab" --> U2["Người nhận To/Cc & Trợ lý CTSV"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL (tasks, recipients, assignments, email_reminders), Storage & Google API")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc task, To/Cc, SV, tệp Cloud, OAuth)"| P
    P -->|"D4 (status='Đã gửi', Bulk INSERT log, đồng bộ Lịch)"| DB
```

## Hình 2.14. Sơ đồ luồng dữ liệu - Tự động quét và gửi email nhắc việc trước hạn (Cron)
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 20** (*Trang 26 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.14: SƠ ĐỒ LUỒNG DỮ LIỆU - TỰ ĐỘNG QUÉT VÀ GỬI EMAIL NHẮC VIỆC TRƯỚC HẠN (CRON)]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_14_DFD_Cron_NhacViec.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Cờ khóa chống trùng remindersRunning, múi giờ Asia/Ho_Chi_Minh, MailQueue"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Bộ lập lịch (cron-job.org / node-cron)"] -- "D1: Tín hiệu 14p (x-cron-secret)" --> IN["Thiết bị nhập: HTTP Trigger / Timer"]
        IN -- "D1" --> P(["Xử lý Quét Hạn & Gửi Nhắc Tự động"])
        P -- "D5: Email nhắc hạn (chỉ nhóm To)" --> OUT["Thiết bị xuất: Gmail API (443) / SMTP"]
        OUT -- "D6: Thư nhắc trong hộp thư" --> U2["Người nhận chính (Nhóm To)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng tasks, users, task_recipients, email_reminders")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Đọc việc 'Đã gửi' sắp hạn chưa nhắc)"| P
    P -->|"D4 (Đóng việc quá hạn & Bulk INSERT 'Nhắc tự động')"| DB
```

## Hình 2.15. Sơ đồ luồng dữ liệu - Tra cứu và quản lý tủ hồ sơ tệp đính kèm
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 20** (*Trang 26 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.15: SƠ ĐỒ LUỒNG DỮ LIỆU - TRA CỨU VÀ QUẢN LÝ TỦ HỒ SƠ TỆP ĐÍNH KÈM]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_15_DFD_TuHoSo_DinhKem.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Cây gom nhóm theo tháng YYYY-MM, cờ kiểm tra tồn tại file_exists"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Từ khóa, lọc tháng/loại/xóa" --> IN["Thiết bị nhập: Bàn phím, Chuột (/ho-so)"]
        IN -- "D1" --> P(["Xử lý Tủ Hồ sơ & Xóa An toàn"])
        P -- "D5: Danh sách tệp & link tải" --> OUT["Thiết bị xuất: Màn hình Web / Tải tệp"]
        OUT -- "D6: Cây hồ sơ tháng & tệp gốc" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng tasks, task_attachments & Supabase Storage")]
    RAM <-->|"D2"| P
    DB -->|"D3 (JOIN task_attachments & tasks theo created_by)"| P
    P -->|"D4 (DELETE bản ghi & unlinkIfOrphan khi mồ côi)"| DB
```

## Hình 2.16. Sơ đồ luồng dữ liệu - Thống kê báo cáo KPI và xuất file Excel
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.3. Sơ đồ luồng dữ liệu — **Trang 21** (*Trang 27 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.16: SƠ ĐỒ LUỒNG DỮ LIỆU - THỐNG KÊ BÁO CÁO KPI VÀ XUẤT FILE EXCEL]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_16_DFD_BaoCao_KPI_Excel.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    RAM["Bộ nhớ trong (RAM): Whitelist REPORT_GROUPS, taskSummary, chartData & Workbook SheetJS"]
    subgraph PIPE["LUỒNG XỬ LÝ CHÍNH (KHUNG D1 - D6)"]
        direction LR
        U1["Người dùng (Trợ lý CTSV)"] -- "D1: Chọn Kỳ, Ngày & Xuất Excel" --> IN["Thiết bị nhập: Chuột (/bao-cao)"]
        IN -- "D1" --> P(["Xử lý Gom nhóm KPI & Xuất SheetJS"])
        P -- "D5: Số liệu kỳ & tệp .xlsx" --> OUT["Thiết bị xuất: Biểu đồ Recharts & File"]
        OUT -- "D6: 5 thẻ KPI, Biểu đồ & Excel" --> U2["Người dùng (Trợ lý CTSV)"]
    end
    DB[("Bộ nhớ phụ — PostgreSQL: Bảng tasks (date_trunc & COUNT FILTER)")]
    RAM <-->|"D2"| P
    DB -->|"D3 (Gom nhóm 5 chỉ số theo kỳ)"| P
    P -->|"D4 (closeExpiredTasks chốt việc quá hạn)"| DB
```

## Hình 2.17. Sơ đồ tuần tự - Tiếp nhận và chuyển đổi văn bản eOffice thành công việc
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.4. Sơ đồ tuần tự — **Trang 21** (*Trang 27 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.17: SƠ ĐỒ TUẦN TỰ - TIẾP NHẬN VÀ CHUYỂN ĐỔI VĂN BẢN EOFFICE THÀNH CÔNG VIỆC]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_17_Seq_eOffice_CreateTask.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
sequenceDiagram
    autonumber
    actor User as Trợ lý CTSV
    participant UI as EOfficePage.tsx
    participant API as server.js
    participant EOF as eoffice.service.js
    participant Cloud as Supabase Storage
    participant DB as PostgreSQL

    User->>UI: Chọn văn bản & bấm 'Tạo công việc'
    UI->>API: POST /api/eoffice/documents/:id/create-task (Bearer JWT)
    API->>EOF: getDocumentDetail(docId)
    EOF-->>API: Trích yếu, số hiệu & danh sách tệp gốc
    API->>DB: INSERT INTO tasks (status='Nháp', eoffice_id, created_by)
    DB-->>API: Bản ghi công việc mới (taskId)

    loop Từng tệp đính kèm gốc của văn bản
        API->>EOF: downloadAttachment(docId, attId)
        EOF-->>API: Buffer dữ liệu tệp
        API->>API: Tính mã băm SHA-256 (file_hash)
        API->>DB: Tra cứu file_hash trong task_attachments
        alt Mã băm SHA-256 chưa có trên Cloud
            API->>Cloud: uploadBuffer(files/{hash}.ext)
            Cloud-->>API: publicUrl trên Supabase Storage
        else Đã tồn tại mã băm
            API->>API: Tái sử dụng file_url cũ (chống lưu trùng)
        end
        API->>DB: INSERT INTO task_attachments (file_type TEXT, file_hash)
    end

    API-->>UI: JSON { success: true, data: task, attachments }
    UI-->>User: Tăng số việc liên quan & mở tab Soạn trên Workspace
```

## Hình 2.18. Sơ đồ tuần tự - Soạn thảo công việc, trợ lý AI và gửi email thông báo
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.4. Sơ đồ tuần tự — **Trang 21 – 22** (*Trang 27 – 28 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.18: SƠ ĐỒ TUẦN TỰ - SOẠN THẢO CÔNG VIỆC, TRỢ LÝ AI VÀ GỬI EMAIL THÔNG BÁO]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_18_Seq_SoanThao_AI_GuiMail.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
sequenceDiagram
    autonumber
    actor User as Trợ lý CTSV
    participant UI as TaskCompose.tsx
    participant API as server.js
    participant Cloud as Supabase Storage
    participant AI as Gemini AI API
    participant Mail as mail.service.js (MailQueue)
    participant Ext as Gmail API / SMTP & GCal
    participant DB as PostgreSQL

    User->>UI: Bấm 'AI soạn từ file' (tự lưu nháp nếu tab mới)
    UI->>API: POST /api/tasks/:id/draft-email (attachment_ids)
    API->>Cloud: Tải buffer các tệp đính kèm đã chọn
    API->>API: Trích chữ (PDF/Word/Excel) hoặc Base64 Vision
    API->>AI: Gửi System Prompt hành chính + tài liệu
    AI-->>API: JSON { subject, body }
    API-->>UI: Điền Tiêu đề & Nội dung vào TipTap Editor

    User->>UI: Chọn SV phân công, người nhận To/Cc & bấm 'Gửi'
    UI->>API: persistTask() + POST /api/tasks/:id/send
    API->>DB: Đọc task, To/Cc, SV phân công & token OAuth/SMTP
    API->>Cloud: Tải tệp, ghép bảng SV / Excel (> 50 SV), kiểm tra ≤ 25MB
    API->>Mail: Đưa tác vụ vào MailQueue (concurrency = 2)
    Mail->>Ext: Gửi qua Gmail REST API (443) hoặc fallback SMTP Pool
    Ext-->>Mail: Xác nhận gửi thành công
    API->>DB: UPDATE status='Đã gửi' & Bulk INSERT email_reminders
    API->>Ext: Đồng bộ hạn chót lên Google Calendar (nếu có deadline)
    API-->>UI: Thông báo gửi thành công, đóng tab & làm mới danh sách
```

## Hình 2.19. Sơ đồ tuần tự - Tự động quét và phát hành email nhắc việc trước hạn (Cron Job)
- **Vị trí trong `DACN_CTSV_final`:** Chương 2: Xác định và Mô hình hóa Yêu cầu Phần mềm — Mục 2.3.4. Sơ đồ tuần tự — **Trang 22** (*Trang 28 / 56*).
- **Thay thế khung ghi chú:** `[Hình 2.19: SƠ ĐỒ TUẦN TỰ - TỰ ĐỘNG QUÉT VÀ PHÁT HÀNH EMAIL NHẮC VIỆC TRƯỚC HẠN (CRON JOB)]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_2_19_Seq_Cron_NhacViec.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
sequenceDiagram
    autonumber
    participant Cron as cron-job.org (14p) / node-cron
    participant Worker as runReminders()
    participant DB as PostgreSQL
    participant Mail as mail.service.js (MailQueue)
    participant Gmail as Gmail API (443) / SMTP Pool

    Cron->>Worker: POST /api/reminders/run (x-cron-secret) hoặc REMIND_CRON
    Worker->>Worker: Kiểm tra & bật khóa chống trùng remindersRunning = true
    Worker->>DB: closeExpiredTasks(): UPDATE 'Đã gửi' quá hạn sang 'Kết thúc'
    Worker->>DB: Truy vấn việc 'Đã gửi' trong ngưỡng remind_before_days
    DB-->>Worker: Danh sách công việc sắp đến hạn

    loop Duyệt từng công việc sắp đến hạn
        Worker->>DB: Kiểm tra email_reminders (chưa có 'Nhắc tự động')
        alt Công việc chưa từng được nhắc hạn
            Worker->>DB: Đọc cấu hình OAuth / SMTP cá nhân của chủ việc (created_by)
            Worker->>Mail: Đẩy vào MailQueue gửi nhóm To (loại trừ nhóm Cc)
            Mail->>Gmail: Chuyển phát email nhắc hạn (múi giờ Asia/Ho_Chi_Minh)
            Gmail-->>Mail: Xác nhận gửi thành công
            Worker->>DB: Bulk INSERT (UNNEST) vào email_reminders ('Nhắc tự động')
        end
    end

    Worker-->>Cron: Giải phóng khóa remindersRunning = false & trả kết quả JSON
```

## Hình 3.1. Kiến trúc phân lớp ba tầng và tích hợp dịch vụ ngoài của hệ thống
- **Vị trí trong `DACN_CTSV_final`:** Chương 3: Thiết kế Hệ thống — Mục 3.1. Kiến trúc hệ thống — **Trang 22** (*Trang 28 / 56*).
- **Thay thế khung ghi chú:** `[Hình 3.1: KIẾN TRÚC PHÂN LỚP BA TẦNG VÀ TÍCH HỢP DỊCH VỤ NGOÀI CỦA HỆ THỐNG]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_3_01_KienTruc_HeThong.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TB
    subgraph L1["1. TẦNG TRÌNH DIỄN (FRONTEND — VERCEL SPA)"]
        direction LR
        FE1["React 19 + TypeScript + Vite 8 (vercel.json SPA Rewrite)"]
        FE2["Ant Design 6 + Chế độ Sáng / Tối (darkAlgorithm)"]
        FE3["TipTap / ProseMirror Editor + DOMPurify"]
        FE4["Recharts 3 (Biểu đồ) & SheetJS 0.20 (Xuất Excel)"]
    end

    subgraph L2["2. TẦNG XỬ LÝ NGHIỆP VỤ (BACKEND — NODE.JS / EXPRESS 5 TRÊN RENDER)"]
        direction TB
        SEC["Bảo mật: CORS Whitelist | Rate-limit (8 lần/15p) | requireAuth (JWT 12h) | RBAC (admin/staff) | x-cron-secret"]
        S_EOF["eoffice.service.js: Adapter Pattern (Mock | HTTP)"]
        S_AI["ai.service.js: Gemini 3.5 Flash Lite (Text + Vision)"]
        S_STO["storage.service.js: Multer (≤ 20MB) + SHA-256 + unlinkIfOrphan"]
        S_MAIL["mail.service.js: Hybrid Gmail API (443) + SMTP Pool + MailQueue"]
        S_CAL["googleCalendar.service.js: OAuth 2.0 (HMAC + AES-256-GCM)"]
        S_CRON["runReminders(): Khóa chống trùng + closeExpiredTasks + Bulk INSERT"]
    end

    subgraph L3["3. TẦNG DỮ LIỆU (SUPABASE CLOUD)"]
        DB[("PostgreSQL 15+ (11 Bảng chuẩn 3NF, pg.Pool SSL :6543)")]
        CLOUD[("Supabase Storage (Bucket task-attachments + Fallback /uploads)")]
    end

    subgraph L4["4. TẦNG DỊCH VỤ TÍCH HỢP BÊN NGOÀI"]
        EXT1["Cổng Đào tạo DLU Proxy API"]
        EXT2["Hệ thống Văn bản eOffice Trường"]
        EXT3["Google Gemini Multimodal API"]
        EXT4["Google Cloud (Gmail API & Calendar API)"]
        EXT5["cron-job.org (Kích hoạt nhắc việc 14 phút/lần)"]
    end

    L1 <-->|"HTTPS / RESTful JSON + Bearer JWT"| L2
    L2 <-->|"pg.Pool SSL & Storage SDK"| L3
    L2 <-->|"HTTPS REST / OAuth 2.0 / SMTP"| L4
```

## Hình 3.2. Sơ đồ lớp mức phân tích (Analysis Class Diagram)
- **Vị trí trong `DACN_CTSV_final`:** Chương 3: Thiết kế Hệ thống — Mục 3.2. Mô tả các thành phần trong hệ thống — **Trang 25** (*Trang 31 / 56*).
- **Thay thế khung ghi chú:** `[Hình 3.2: SƠ ĐỒ LỚP MỨC PHÂN TÍCH (ANALYSIS CLASS DIAGRAM)]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_3_02_SoDo_Lop_PhanTich.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
classDiagram
    direction TB

    class User {
        +int id
        +string username
        +string password_hash
        +string role
        +string smtp_user
        +text smtp_pass_enc
        +text google_refresh_token_enc
        +jsonb google_reminder_rules
        +login()
        +changePassword()
        +savePersonalSmtp()
        +connectGoogleOAuth()
    }

    class Semester {
        +int id
        +string term
        +string academic_year
        +string name
        +validateConsecutiveYear()
        +create()
    }

    class Teacher {
        +int id
        +string full_name
        +string email
        +string phone
        +string department
        +softDeleteEmail()
        +restoreOrCreate()
    }

    class Class {
        +string class_code
        +string class_name
        +string email
        +int teacher_id
        +assignTeacher()
        +updateEmail()
    }

    class Student {
        +string student_id
        +string first_name
        +string last_name
        +string class_id
        +string study_program_id
        +string email
        +string phone
        +syncFromDLU()
        +updateContact()
        +getAssignments()
    }

    class Task {
        +int id
        +string title
        +text content
        +datetime deadline
        +string priority
        +string status
        +string source
        +string semester
        +string task_type
        +string eoffice_id
        +string google_event_id
        +int created_by
        +int remind_before_days
        +persistTask()
        +syncToGoogleCalendar()
        +closeExpiredTasks()
    }

    class TaskRecipient {
        +int id
        +int task_id
        +string recipient_email
        +string recipient_name
        +string recipient_group
        +string kind
        +syncRecipients()
    }

    class TaskAttachment {
        +int id
        +int task_id
        +string file_name
        +text file_url
        +text file_type
        +string file_hash
        +uploadToStorage()
        +unlinkIfOrphan()
    }

    class TaskAssignment {
        +int id
        +int task_id
        +string student_id
        +string class_code
        +string status
        +assignBulk()
        +exportAssignmentExcel()
    }

    class EmailReminder {
        +int id
        +int task_id
        +string recipient_email
        +string subject
        +string send_type
        +string kind
        +sendOfficialEmail()
        +runReminders()
    }

    class CcContact {
        +int id
        +string name
        +string email
        +autoSeedCc()
    }

    Teacher "1" --> "0..*" Class : Chu nhiem
    Class "1" *-- "0..*" Student : Gom SV
    User "1" --> "0..*" Task : Tao va so huu
    Task ..> Semester : Tham chieu hoc ky
    CcContact ..> Task : Nap mac dinh Cc
    Task "1" *-- "1..*" TaskRecipient : Danh sach nhan
    Task "1" *-- "0..*" TaskAttachment : Dinh kem tep
    Task "1" *-- "0..*" EmailReminder : Nhat ky email
    Task "1" o-- "0..*" TaskAssignment : Phan cong SV
    Student "1" o-- "0..*" TaskAssignment : Tham gia
```

## Hình 4.1. Sơ đồ logic hoàn chỉnh (Mô hình dữ liệu quan hệ)
- **Vị trí trong `DACN_CTSV_final`:** Chương 4: Thiết kế Dữ liệu — Mục 4.1. Sơ đồ logic — **Trang 27** (*Trang 33 / 56*).
- **Thay thế khung ghi chú:** `[Hình 4.1: SƠ ĐỒ LOGIC HOÀN CHỈNH (MÔ HÌNH DỮ LIỆU QUAN HỆ)]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_4_01_SoDo_Logic_ERD.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
erDiagram
    users {
        SERIAL id PK
        VARCHAR username UK
        VARCHAR password_hash
        VARCHAR role
        VARCHAR smtp_user
        TEXT smtp_pass_enc
        VARCHAR google_email
        TEXT google_refresh_token_enc
        JSONB google_reminder_rules
        TIMESTAMPTZ created_at
    }

    semesters {
        SERIAL id PK
        VARCHAR term
        VARCHAR academic_year
        VARCHAR name UK
        TIMESTAMPTZ created_at
    }

    teachers {
        SERIAL id PK
        VARCHAR full_name
        VARCHAR email UK
        VARCHAR phone
        VARCHAR department
        TIMESTAMPTZ created_at
    }

    classes {
        VARCHAR class_code PK
        VARCHAR class_name
        VARCHAR email
        INT teacher_id FK
        TIMESTAMPTZ created_at
    }

    students {
        VARCHAR student_id PK
        VARCHAR first_name
        VARCHAR last_name
        VARCHAR class_id FK
        VARCHAR study_program_id
        VARCHAR birth_day
        VARCHAR gender
        INTEGER role_id
        VARCHAR email
        VARCHAR phone
        BOOLEAN is_in_class
        TIMESTAMPTZ updated_at
    }

    tasks {
        SERIAL id PK
        VARCHAR title
        TEXT content
        TIMESTAMPTZ deadline
        VARCHAR priority
        VARCHAR status
        VARCHAR source
        VARCHAR semester
        VARCHAR task_type
        VARCHAR ref_doc_number
        VARCHAR eoffice_id
        VARCHAR google_event_id
        INT created_by FK
        INT remind_before_days
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
    }

    task_recipients {
        SERIAL id PK
        INT task_id FK
        VARCHAR recipient_email
        VARCHAR recipient_name
        VARCHAR recipient_group
        VARCHAR kind
        TIMESTAMPTZ created_at
    }

    task_attachments {
        SERIAL id PK
        INT task_id FK
        VARCHAR file_name
        TEXT file_url
        VARCHAR file_size
        TEXT file_type
        VARCHAR file_hash
        TIMESTAMPTZ uploaded_at
    }

    task_assignments {
        SERIAL id PK
        INT task_id FK
        VARCHAR student_id FK
        VARCHAR class_code FK
        VARCHAR status
        TEXT note
        TIMESTAMPTZ created_at
    }

    email_reminders {
        SERIAL id PK
        INT task_id FK
        VARCHAR recipient_email
        VARCHAR subject
        TEXT body_content
        VARCHAR send_type
        VARCHAR kind
        TIMESTAMPTZ sent_at
        VARCHAR status
    }

    cc_contacts {
        SERIAL id PK
        VARCHAR name
        VARCHAR email UK
        TIMESTAMPTZ created_at
    }

    users ||--o{ tasks : "created_by"
    teachers |o--o{ classes : "teacher_id"
    classes ||--|{ students : "class_id"
    tasks ||--|{ task_recipients : "task_id"
    tasks ||--o{ task_attachments : "task_id"
    tasks ||--o{ task_assignments : "task_id"
    tasks ||--o{ email_reminders : "task_id"
    students ||--o{ task_assignments : "student_id"
    classes ||--o{ task_assignments : "class_code" 
```

## Hình 5.1. Sơ đồ liên kết màn hình và luồng điều hướng của hệ thống
- **Vị trí trong `DACN_CTSV_final`:** Chương 5: Thiết kế Màn hình — Mục 5.1. Sơ đồ liên kết màn hình — **Trang 37** (*Trang 43 / 56*).
- **Thay thế khung ghi chú:** `[Hình 5.1: SƠ ĐỒ LIÊN KẾT MÀN HÌNH VÀ LUỒNG ĐIỀU HƯỚNG CỦA HỆ THỐNG]`
- **Tệp ảnh PNG đã vẽ sẵn:** `So_do/images/Hinh_5_01_LienKet_ManHinh.png`

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart TD
    LOGIN["[SCR-01] Màn hình Đăng nhập (/dang-nhap)"]
    HEADER["Thanh Điều hướng Chính (Header): Menu | Chuông Thông báo | Chế độ Sáng/Tối | Tài khoản"]

    DASH["Tổng quan Dashboard (/)"]
    TASKS["[SCR-02] Workspace: Danh sách Công việc (/cong-viec)"]
    EOFFICE["[SCR-04] Tiếp nhận Văn bản eOffice (/eoffice)"]
    STUDENTS["[SCR-03] Quản lý Dữ liệu Đào tạo (/sinh-vien)"]
    RECORDS["[SCR-05] Tủ Hồ sơ Cloud (/ho-so)"]
    REPORTS["[SCR-06] Báo cáo & Thống kê KPI (/bao-cao)"]
    SETTINGS["Cài đặt & Quản trị Tài khoản (/cai-dat)"]

    COMPOSE["[SCR-02] Tab Soạn / Sửa Đa tab (TipTap + Lưu nháp + Phân công SV + Gửi)"]
    DRW_TASK["[SCR-07] Drawer Chi tiết Công việc & Lịch sử gửi"]
    DRW_EOF["Drawer Chi tiết Văn bản eOffice"]
    DRW_STU["Drawer Hồ sơ Phân công Sinh viên"]

    MOD_SEM["Modal Quản lý Học kỳ (HK1/HK2/HK3)"]
    MOD_DIR["Modal Danh bạ Toàn Khoa (GVCN, Lớp, CC)"]
    MOD_AI["Modal Trợ lý AI Gemini"]

    LOGIN -- "Xác thực JWT thành công (12h)" --> HEADER
    HEADER --> DASH
    HEADER --> TASKS
    HEADER --> EOFFICE
    HEADER --> STUDENTS
    HEADER --> RECORDS
    HEADER --> REPORTS
    HEADER --> SETTINGS

    DASH -- "Click KPI (?status / ?upcoming=1)" --> TASKS
    HEADER -- "Click Chuông (?taskId=...)" --> DRW_TASK
    TASKS <-->|"Soạn mới / Sửa"| COMPOSE
    TASKS -- "Click dòng công việc" --> DRW_TASK
    DRW_TASK -- "Nút Chỉnh sửa" --> COMPOSE

    EOFFICE -- "Chọn văn bản" --> DRW_EOF
    DRW_EOF -- "1-click Tạo công việc mới" --> COMPOSE

    STUDENTS -- "Xem lịch sử SV" --> DRW_STU

    COMPOSE --> MOD_SEM
    COMPOSE --> MOD_DIR
    COMPOSE --> MOD_AI
```

---

# PHẦN B. PHỤ LỤC DỰ PHÒNG — 8 SƠ ĐỒ LUỒNG DỮ LIỆU TỔNG QUAN CẤP PHÂN HỆ

> Dùng bổ sung vào Phụ lục báo cáo hoặc Slide thuyết trình khi cần giải thích luồng dữ liệu tổng thể của từng phân hệ.

## Phụ lục B.1. DFD Phân hệ 1 — Quản trị Tài khoản, Xác thực & Tích hợp Cá nhân

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    Admin["Quản trị viên (admin)"]
    User["Trợ lý CTSV (admin / staff)"]
    GoogleCloud["Google OAuth 2.0 & Calendar API"]

    subgraph P1["1.0 Quản trị, Xác thực & Tích hợp Cá nhân"]
        P1_1["1.1 Đăng nhập & Rate-limit (8 lần/15p)"]
        P1_2["1.2 Middleware requireAuth & RBAC"]
        P1_3["1.3 Quản lý Tài khoản (/api/users)"]
        P1_4["1.4 Cấu hình SMTP Cá nhân (AES-256-GCM)"]
        P1_5["1.5 Kết nối Google OAuth & Quy tắc Lịch"]
    end

    D_Users[("PostgreSQL: Bảng users")]
    LocalStore[("Trình duyệt: LocalStorage")]

    User -- "Username, Password" --> P1_1
    P1_1 <-->|"Đối chiếu Bcrypt"| D_Users
    P1_1 -- "JWT Token (12h)" --> LocalStore
    LocalStore -- "Bearer Token" --> P1_2
    Admin -- "Tạo / Sửa / Xóa user" --> P1_3
    P1_3 <--> D_Users
    User -- "Gmail + App Password" --> P1_4
    P1_4 -->|"Mã hóa AES-256-GCM"| D_Users
    User -- "Ủy quyền OAuth" --> P1_5
    P1_5 <-->|"Trao đổi Refresh Token"| GoogleCloud
    P1_5 -->|"Lưu token mã hóa & rules"| D_Users
```

## Phụ lục B.2. DFD Phân hệ 2 — Quản lý Dữ liệu Đào tạo & Danh bạ Toàn Khoa

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]
    DLU["Cổng Đào tạo DLU Proxy API"]

    subgraph P2["2.0 Quản lý Dữ liệu Đào tạo & Danh bạ"]
        P2_1["2.1 Đồng bộ SV theo Lớp (UPSERT)"]
        P2_2["2.2 Tra cứu SV & Sửa Email/SĐT CTSV"]
        P2_3["2.3 Quản lý Lớp & Gán GVCN"]
        P2_4["2.4 Danh bạ GVCN (Gỡ mềm / Khôi phục) & CC"]
    end

    D_Stu[("Bảng students")]
    D_Cls[("Bảng classes")]
    D_Tch[("Bảng teachers")]
    D_Cc[("Bảng cc_contacts")]

    User -- "Chọn mã lớp" --> P2_1
    P2_1 <-->|"POST X-API-KEY"| DLU
    P2_1 -->|"ON CONFLICT DO UPDATE"| D_Cls
    P2_1 -->|"Giữ nguyên Email/SĐT CTSV"| D_Stu
    User <--> P2_2
    P2_2 <--> D_Stu
    User <--> P2_3
    P2_3 <--> D_Cls
    P2_3 <--> D_Tch
    User <--> P2_4
    P2_4 <--> D_Tch
    P2_4 <--> D_Cc
```

## Phụ lục B.3. DFD Phân hệ 3 — Tích hợp Văn bản eOffice (Adapter Pattern)

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]
    EOfficeAPI["Máy chủ eOffice Trường (HTTP / Mock)"]

    subgraph P3["3.0 Tiếp nhận & Chuyển đổi Văn bản eOffice"]
        P3_1["3.1 Adapter eoffice.service.js"]
        P3_2["3.2 Ghép số lượng Công việc liên quan"]
        P3_3["3.3 Tạo Công việc Nháp 1-click"]
        P3_4["3.4 Tải tệp & Băm SHA-256 chống trùng"]
    end

    D_Tasks[("Bảng tasks")]
    D_Att[("Bảng task_attachments")]
    Cloud[("Supabase Storage / uploads")]

    User -- "Duyệt & lọc văn bản" --> P3_2
    P3_2 <--> P3_1
    P3_1 <--> EOfficeAPI
    D_Tasks -->|"Đếm theo eoffice_id"| P3_2
    User -- "Bấm Tạo công việc" --> P3_3
    P3_3 -->|"INSERT Nháp"| D_Tasks
    P3_3 --> P3_4
    P3_4 <-->|"Tải luồng nhị phân"| P3_1
    P3_4 -->|"files/{sha256}.ext"| Cloud
    P3_4 -->|"Lưu metadata & file_hash"| D_Att
```

## Phụ lục B.4. DFD Phân hệ 4 — Quản lý Học kỳ, Soạn thảo Đa tab & Trợ lý AI Gemini

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]
    Gemini["Google Gemini AI (Text & Vision)"]

    subgraph P4["4.0 Học kỳ, Workspace Đa tab & AI Soạn thảo"]
        P4_0["4.0 Quản lý Học kỳ (HK1/HK2/HK3)"]
        P4_1["4.1 Workspace Đa tab & Auto-save"]
        P4_2["4.2 Lưu nháp persistTask (createdTaskIdRef)"]
        P4_3["4.3 Trích xuất Văn bản / Ảnh Scan"]
        P4_4["4.4 Gọi Gemini AI sinh {subject, body}"]
    end

    D_Sem[("Bảng semesters")]
    D_Tasks[("Bảng tasks & recipients")]
    Cloud[("Supabase Storage / uploads")]

    User <--> P4_0
    P4_0 <--> D_Sem
    User <--> P4_1
    P4_1 --> P4_2
    P4_2 <-->|"INSERT lần đầu / UPDATE lần sau"| D_Tasks
    User -- "Chọn tệp soạn AI" --> P4_3
    Cloud --> P4_3
    P4_3 --> P4_4
    P4_4 <--> Gemini
    P4_4 -- "Điền Tiêu đề & Nội dung" --> P4_1
```

## Phụ lục B.5. DFD Phân hệ 5 — Nghiệp vụ Phân công Sinh viên

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]

    subgraph P5["5.0 Huy động & Phân công Sinh viên"]
        P5_1["5.1 Lọc SV đa lớp & preserveSelectedRowKeys"]
        P5_2["5.2 Xem trước bảng SV trong Editor (ProseMirror)"]
        P5_3["5.3 Lưu hàng loạt & Tự chuyển Chiến dịch"]
        P5_4["5.4 Hồ sơ lịch sử phân công từng SV"]
    end

    D_Stu[("Bảng students")]
    D_Asg[("Bảng task_assignments")]
    D_Tasks[("Bảng tasks")]

    D_Stu --> P5_1
    User <--> P5_1
    P5_1 --> P5_2
    P5_1 --> P5_3
    P5_3 -->|"UNIQUE(task_id, student_id)"| D_Asg
    P5_3 -->|"task_type='ChienDichPhanCong'"| D_Tasks
    D_Asg --> P5_4
    D_Tasks --> P5_4
    P5_4 --> User
```

## Phụ lục B.6. DFD Phân hệ 6 — Phát hành Email Hybrid, Đồng bộ Lịch & Cron Nhắc hạn

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]
    Cron["cron-job.org (14p) / node-cron"]
    GoogleAPI["Gmail API (443) / SMTP & Google Calendar"]
    Recipients["Người nhận Email (To / Cc)"]

    subgraph P6["6.0 Gửi Email Hybrid, Lịch & Nhắc việc Tự động"]
        P6_1["6.1 Ghép bảng SV HTML / Excel & Kiểm tra ≤ 25MB"]
        P6_2["6.2 Hàng đợi MailQueue (Gmail API / SMTP Pool)"]
        P6_3["6.3 Đồng bộ sự kiện Google Calendar"]
        P6_4["6.4 Worker runReminders & closeExpiredTasks"]
    end

    DB[("PostgreSQL: tasks, users, recipients, email_reminders")]
    Cloud[("Supabase Storage")]

    User -- "Bấm Gửi" --> P6_1
    DB --> P6_1
    Cloud --> P6_1
    P6_1 --> P6_2
    P6_2 --> GoogleAPI
    GoogleAPI --> Recipients
    P6_2 -->|"status='Đã gửi' & Bulk INSERT"| DB
    P6_2 --> P6_3
    P6_3 --> GoogleAPI
    Cron -- "x-cron-secret" --> P6_4
    P6_4 <--> DB
    P6_4 -- "Chỉ nhắc nhóm To" --> P6_2
```

## Phụ lục B.7. DFD Phân hệ 7 — Tủ Hồ sơ Số hóa & Lưu trữ Đám mây Chống trùng

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]

    subgraph P7["7.0 Tủ Hồ sơ Số hóa & Chống trùng SHA-256"]
        P7_1["7.1 Kiểm tra Multer (≤ 20MB) & Băm SHA-256"]
        P7_2["7.2 Tái dùng URL cũ hoặc Upload Supabase Storage"]
        P7_3["7.3 Cây Hồ sơ theo Tháng YYYY-MM & Tìm kiếm"]
        P7_4["7.4 Xóa an toàn unlinkIfOrphan (Đếm tham chiếu)"]
    end

    D_Att[("Bảng task_attachments & tasks")]
    Cloud[("Supabase Storage / uploads")]

    User -- "Tải tệp lên" --> P7_1
    P7_1 <-->|"Tra cứu file_hash"| D_Att
    P7_1 --> P7_2
    P7_2 -->|"files/{hash}.ext"| Cloud
    P7_2 --> D_Att
    User <--> P7_3
    D_Att --> P7_3
    User -- "Xóa tệp" --> P7_4
    P7_4 <--> D_Att
    P7_4 -->|"Chỉ xóa khi COUNT = 0"| Cloud
```

## Phụ lục B.8. DFD Phân hệ 8 — Dashboard, Chuông Thông báo, Báo cáo Đa kỳ & Xuất Excel

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#ffffff', 'primaryTextColor': '#000000', 'primaryBorderColor': '#000000', 'lineColor': '#000000', 'secondaryColor': '#ffffff', 'tertiaryColor': '#ffffff', 'background': '#ffffff', 'mainBkg': '#ffffff', 'secondBkg': '#ffffff', 'tertiaryBkg': '#ffffff', 'nodeBorder': '#000000', 'clusterBkg': '#ffffff', 'clusterBorder': '#000000', 'defaultLinkColor': '#000000', 'titleColor': '#000000', 'edgeLabelBackground': '#ffffff', 'actorBkg': '#ffffff', 'actorBorder': '#000000', 'actorTextColor': '#000000', 'actorLineColor': '#000000', 'signalColor': '#000000', 'signalTextColor': '#000000', 'labelBoxBkgColor': '#ffffff', 'labelBoxBorderColor': '#000000', 'labelTextColor': '#000000', 'loopTextColor': '#000000', 'activationBorderColor': '#000000', 'activationBkgColor': '#ffffff', 'attributeBackgroundColorOdd': '#ffffff', 'attributeBackgroundColorEven': '#f8f8f8', 'fontFamily': 'Arial, Times New Roman, sans-serif', 'fontSize': '15px'}}}%%
flowchart LR
    User["Trợ lý CTSV"]

    subgraph P8["8.0 Thống kê KPI, Biểu đồ & Xuất Báo cáo Excel"]
        P8_1["8.1 Dashboard KPI & Việc sắp hạn (3 - 7 ngày)"]
        P8_2["8.2 Chuông Thông báo & Deep-link (?taskId=...)"]
        P8_3["8.3 Gom nhóm SQL date_trunc & COUNT FILTER"]
        P8_4["8.4 Biểu đồ cột chồng Recharts & Xuất SheetJS .xlsx"]
    end

    D_Tasks[("PostgreSQL: Bảng tasks (created_by)")]
    LocalStore[("LocalStorage: ctsv_read_notifs")]

    D_Tasks --> P8_1
    P8_1 --> User
    D_Tasks --> P8_2
    LocalStore <--> P8_2
    P8_2 --> User
    User -- "Chọn Kỳ & Khoảng ngày" --> P8_3
    P8_3 <-->|"closeExpiredTasks + GROUP BY kỳ"| D_Tasks
    P8_3 --> P8_4
    P8_4 -- "Biểu đồ & Tệp .xlsx" --> User
```
