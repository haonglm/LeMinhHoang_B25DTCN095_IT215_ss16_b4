
# Phần 1: Phân tích và đề xuất đa giải pháp cấu hình

# Khóa ngoại đóng vai trò :
#   Vai trò: Làm cầu nối liên kết dữ liệu giữa các bảng với nhau
#   Vị trí: Bắt buộc phải đặt ở bảng trung gian (Enrollment)
#   Tại sao: Vì mối quan hệ N-N không thể lưu trực tiếp danh sách ID vào bảng Student hay Course được (vi phạm quy tắc thiết kế DB). Do đó phải tách thành bảng trung gian để chuyển N-N thành hai mối quan hệ 1-N dễ quản lý hơn.

# Tham số back_populates KHÔNG bắt buộc phải trùng tên bảng dưới DB vì Đây là cấu hình ở tầng Python (ORM). Nó dùng để chỉ ra tên của thuộc tính relationship ở model đối diện để SQLAlchemy tự động đồng bộ dữ liệu 2 chiều khi ta thêm, sửa, xóa.

# Giải pháp 1 Dùng secondary trực tiếp:
#   Cấu hình thuộc tính quan hệ trực tiếp giữa Student và Course
#   Chỉ định bảng trung gian qua tham số `secondary="enrollments"`
#   Khi cần lấy dữ liệu, chỉ cần gọi trực tiếp: course.students hoặc student.courses
#
# Giải pháp 2 Dùng hai quan hệ 1-N:
#   Không dùng tham số secondary
#   Thiết lập quan hệ 1-N từ Student tới Enrollment, và từ Course tới Enrollment
#   Khi cần lấy danh sách sinh viên của khóa học, phải đi đường vòng Lấy danh sách Enrollment trước, sau đó dùng vòng lặp để bóc tách Student ra.


# Bảng so sánh giữa 2 giải pháp:
# | Tiêu chí so sánh                            | Giải pháp 1 (Secondary)                   | Giải pháp 2 (Hai bản 1-N)                     |
# | Độ ngắn gọn của code                        | ngắn gọn                                  | Dài dòng hơn.                                 |
# | Cách truy xuất dữ liệu từ Course -> Student | Gọi thẳng trực tiếp: course.students      | Phải dùng vòng lặp duyệt qua bảng trung gian. |
# | Độ dễ hiểu (mới học)                        | dễ hiểu                                   | rối vì đi đường vòng                          |

# em chọn: Giải pháp 1.
#   Lý do kỹ thuật:
#       Giúp viết code ngắn gọn, sạch sẽ, đúng chuẩn ORM.
#       Truy xuất dữ liệu cực kỳ tiện lợi (chỉ cần course.students là lấy được luôn).
#       Nếu khóa học chưa có ai đăng ký, hệ thống tự trả về danh sách rỗng [] rất an toàn, không lo bị lỗi crash chương trình.

from fastapi import FastAPI
from database import Base, engine
import models 

app = FastAPI()

Base.metadata.create_all(bind=engine)