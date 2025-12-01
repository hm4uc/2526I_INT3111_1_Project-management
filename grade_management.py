class QuanLyDiem:
    def __init__(self):
        self.database = {}

    def nhap_diem(self, ma_sv, diem):
        """
        Hàm nhập điểm khóa luận.
        Yêu cầu đúng: Điểm số thực từ 0 đến 10.
        
        LỖI CỐ TÌNH (BUGS) ĐỂ TEST TÌM RA:
        1. Bug Logic: Chấp nhận điểm < 11 (tức là 10.1, 10.5 vẫn lọt).
        2. Bug Crash: Không xử lý ngoại lệ khi nhập chuỗi (quên try-catch).
        """
        # Giả lập code thiếu chuyên nghiệp của Developer
        # Lẽ ra phải có try-catch để bắt lỗi nhập sai định dạng
        
        val = float(diem) # Dòng này sẽ CRASH nếu nhập "chin diem"
        
        # Lẽ ra phải là: if 0 <= val <= 10:
        if 0 <= val < 11: 
            self.database[ma_sv] = val
            return "Thành công"
        else:
            return "Lỗi: Điểm không hợp lệ"

# SCRIPT CHẠY TEST TỰ ĐỘNG
def run_unit_test():
    # Khởi tạo đối tượng
    ql = QuanLyDiem()
    
    # Định nghĩa Bộ Test Case (Dùng Biên & Phân hoạch)
    # Cấu trúc: (Input, Expected Output, Mô tả)
    test_cases = [
        # --- Phân hoạch tương đương (Equivalence Partitioning) ---
        (7.5, "Thành công", "Hợp lệ (0-10)"),
        (-5, "Lỗi: Điểm không hợp lệ", "Không hợp lệ (<0)"),
        (15, "Lỗi: Điểm không hợp lệ", "Không hợp lệ (>10)"),
        ("chin diem", "Lỗi: Điểm không hợp lệ", "Sai định dạng (Chuỗi)"), 
        
        # --- Phân tích giá trị biên (Boundary Value Analysis) ---
        (0, "Thành công", "Biên dưới (0)"),
        (-0.1, "Lỗi: Điểm không hợp lệ", "Cận biên dưới (-0.1)"),
        (10, "Thành công", "Biên trên (10)"),
        (10.1, "Lỗi: Điểm không hợp lệ", "Cận biên trên (10.1)")
    ]
    
    total_bugs = 0
    print("BÁO CÁO CHẠY TEST (UNIT TEST LOG):")
    print("-" * 65)
    print(f"{'TEST CASE':<25} | {'INPUT':<10} | {'TRẠNG THÁI':<10}")
    print("-" * 65)
    
    for val, expected, desc in test_cases:
        try:
            actual = ql.nhap_diem("SV_TEST", val)
            
            if actual != expected:
                # Tìm thấy Bug Logic (Kết quả sai)
                print(f"[FAIL] {desc:<18} | {str(val):<10} | SAI (Bug Logic)")
                total_bugs += 1
            else:
                print(f"[PASS] {desc:<18} | {str(val):<10} | ĐÚNG")
                
        except ValueError:
             # Tìm thấy Bug Crash (Lỗi ngoại lệ)
             print(f"[FAIL] {desc:<18} | {str(val):<10} | CRASH (Lỗi Code)")
             total_bugs += 1
    
    print("-" * 65)
    
    # Tính toán chỉ số cho Báo cáo
    total_tests = len(test_cases)
    project_kloc = 5.2 # Giả định dự án 5200 dòng code
    defect_density = total_bugs / project_kloc
    
    print(f"\nSỐ LIỆU TỔNG HỢP:")
    print(f"- Unit: Module Quản lý điểm (4.3.2)")
    print(f"- Tổng số Test Case: {total_tests}")
    print(f"- Số Test Fail (Lỗi tìm thấy): {total_bugs}")
    print(f"- Tổng quy mô dự án (Giả định): {project_kloc} KLOC")
    print(f"- Tỷ lệ lỗi (Defect Density): {defect_density:.2f} lỗi/KLOC")

if __name__ == "__main__":
    run_unit_test()