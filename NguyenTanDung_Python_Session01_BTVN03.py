# INPUT (tất cả từ input() -> kiểu str):
#   - name        : str  — họ và tên bệnh nhân
#   - patient_id  : str  — mã bệnh án (ví dụ: BN1024, BA9901)
#   - department  : str  — khoa/phòng khám chỉ định
#
# XỬ LÝ:
#   - Chuẩn hóa name        : strip() + title()
#   - Chuẩn hóa patient_id  : strip() + upper()
#   - Chuẩn hóa department  : strip() + title()
#   - Ghép chuỗi ra phiếu theo định dạng chuẩn:
#       "Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]"
#
# OUTPUT:
#   - In phiếu khám bệnh điện tử ra màn hình Terminal
#
# PSEUDOCODE:
#   1. Nhập name, patient_id, department từ bàn phím
#   2. Chuẩn hóa từng trường (strip, title/upper)
#   3. Ghép chuỗi theo mẫu phiếu chuẩn
#   4. In phiếu ra Terminal

def name_standardization(name: str) -> str:
    # Loại khoảng trắng thừa, viết hoa chữ cái đầu mỗi từ
    return name.strip().title()

def id_standardization(patient_id: str) -> str:
    # Loại khoảng trắng thừa, viết hoa toàn bộ mã
    return patient_id.strip().upper()

def dept_standardization(department: str) -> str:
    # Loại khoảng trắng thừa, chuẩn hóa tên khoa
    return department.strip().title()

def print_receipts(name: str, patient_id: str, department: str) -> None:
    # In phiếu khám bệnh điện tử theo định dạng chuẩn của phòng khám
    receipts = f'Bệnh nhân: {name} - Mã BA: {patient_id} - Chuyển tới: {department}'
    print('\n' + '=' * 60)
    print('            PHIẾU KHÁM BỆNH ĐIỆN TỬ')
    print('=' * 60)
    print(receipts)
    print('=' * 60)
    print('Thông báo xác nhận: Tiếp nhận bệnh nhân thành công!\n')

def main():
    print('=' * 60)
    print('      HỆ THỐNG TIẾP NHẬN BỆNH NHÂN - CLI')
    print('=' * 60)

    # Nhập thông tin từ lễ tân
    name            = input('Họ và tên bệnh nhân : ')
    patient_id      = input('Mã bệnh án          : ')
    department      = input('Khoa/Phòng khám     : ')

    # Chuẩn hóa dữ liệu trước khi in phiếu
    name            = name_standardization(name)
    patient_id      = id_standardization(patient_id)
    department      = dept_standardization(department)

    # Xuất phiếu khám bệnh điện tử
    print_receipts(name, patient_id, department)

if __name__ == '__main__':
    main()