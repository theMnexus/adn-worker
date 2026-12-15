# adn-worker

## Setup và kiểm tra

- Đây là lớp Vast PyWorker chuyển `POST /run` tới server local cổng 18000. Entry point là [worker.py](worker.py), phụ thuộc Python ở [requirements.txt](requirements.txt).
- Worker cho phép xử lý song song và có giới hạn chờ queue 60 giây.
- Kiểm cú pháp bằng `python3 -m py_compile worker.py`. Dùng server giả cục bộ để kiểm hợp đồng request khi sửa. Chạy thử benchmark, queue hoặc cập nhật template Vast trong môi trường đã được cấp quyền.
- Xác nhận phiên bản wrapper, gói bootstrap GPU của backend và endpoint thực tế khi xác minh deploy. Tránh log toàn bộ payload hoặc response SDK vì có thể chứa thông tin xác thực và URL ký.

## Làm việc và bàn giao

- Kiểm tra nhánh, SHA và thay đổi đang có trước khi sửa. Dùng source và test của revision đang làm để xác nhận hành vi. Giữ thay đổi của người khác trong checkout.
- Dùng fixture hoặc môi trường test riêng. Giữ secrets, cookie, URL ký, dữ liệu khách và cấu hình production ngoài commit và log. Cần quyền rõ ràng trước khi dùng cloud, tài nguyên trả phí hoặc thay đổi runtime.
- Kiểm diff và chạy test phù hợp trước khi bàn giao. Ghi nhánh/SHA, test đã chạy và phần cần xác nhận thêm. Cập nhật [changelog](docs/changelog.md) khi đổi hành vi, setup, CI hoặc triển khai.
