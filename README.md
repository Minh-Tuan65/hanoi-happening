# Hanoi Happening

Website cá nhân tổng hợp tin/sự kiện công khai tại Hà Nội.

## Cấu trúc

- `index.html`: giao diện GitHub Pages.
- `data/events.json`: chỉ dành cho sự kiện đã xác minh.
- `data/candidates.json`: bài viết được hệ thống phát hiện; chưa phải sự kiện đã xác minh.
- `scripts/discover_events.py`: lấy bài viết từ Google News RSS, dùng thư viện chuẩn Python.
- `.github/workflows/discover-events.yml`: chạy tự động mỗi 30 phút hoặc chạy thủ công.

## Cài đặt trên repository hiện tại

1. Giải nén ZIP.
2. Tải **toàn bộ nội dung bên trong** thư mục `hanoi-happening-fixed` lên repository `Minh-Tuan65/hanoi-happening`, giữ nguyên cấu trúc thư mục.
3. Commit lên nhánh `main`.
4. Mở **Settings → Actions → General → Workflow permissions**, chọn **Read and write permissions**, lưu lại.
5. Mở **Actions → Discover Hanoi event candidates → Run workflow** để chạy lần đầu.
6. Chờ workflow kết thúc rồi tải lại website bằng `Ctrl + Shift + R`.

GitHub Pages vẫn triển khai từ nhánh `main` và thư mục `/ (root)` như hiện tại.

## Dữ liệu và giới hạn

- Workflow tìm các **bài viết** liên quan đến sự kiện Hà Nội từ Google News RSS. Đây là nguồn khám phá ứng viên, không phải cơ sở xác nhận sự kiện.
- Các bài viết xuất hiện trong tab **Tin mới tìm thấy** và **Tất cả**. Người dùng cần mở nguồn để kiểm tra ngày, địa điểm, tình trạng tổ chức.
- `events.json` ban đầu để trống có chủ ý. Chỉ thêm bản ghi vào đây khi đã xác minh và có đủ thông tin; website chỉ hiển thị các bản ghi có `status: "verified"`.
- Không có crawler chạy trên máy tính cá nhân. Tác vụ chạy trên GitHub-hosted runner.
- RSS có thể bị giới hạn, thay đổi hoặc tạm thời không truy cập được. Workflow không thể đảm bảo phát hiện mọi sự kiện hoặc cập nhật đúng thời gian thực.
- Lịch GitHub Actions có thể chạy trễ; lần đầu có thể chạy thủ công.
- Không cần Supabase cho bản đầu tiên. Chưa có realtime push; website lấy JSON mới nhất khi mở hoặc khi nhấn **Làm mới**.
