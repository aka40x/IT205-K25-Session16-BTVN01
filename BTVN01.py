# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa: xóa khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ
    # Gán kết quả mới vào biến để lưu lại thay đổi
    clean_diagnosis = raw_diagnosis.strip().title()
    
    # Sử dụng append để thêm cả cụm từ vào danh sách thay vì extend
    current_list.append(clean_diagnosis)
    
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# In kết quả duy nhất theo yêu cầu
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)