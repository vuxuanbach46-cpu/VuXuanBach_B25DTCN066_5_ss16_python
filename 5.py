# hàm hiển thị
def display_dashboard(patients) :
  if not patients :
    print("----  KHOA CẤP CỨU HIỆN TẠI ĐANG TRÔNG ----")
    return

  print("--- BẢNG THEO DÕI CA CẤP CỨU --------------------------------------------------")
  for index , value in enumerate(patients , 1) :
    patient_id , name ,  birth_year , name_disease = value.split("|")
    birth_year_first , birth_year_second = birth_year.split(':')
    name_disease_first , name_disease_seconed = name_disease.split(':')
    print(f"{index}. [{patient_id}] {name:<20} | Nhịp tim: {f'{birth_year_second} bpm':<10} | Nhiệt độ: {name_disease_seconed} °C")
  print("-------------------------------------------------------------------------------")

# Tiếp nhận ca cấp cứu mới
def add_patient(records) :
  while True :
    input_id = input("Nhập mã bệnh nhân cấp cứu: ").strip().upper()
    
    if input_id == "" :
      print("Mã bệnh nhân không đc để trống !!")
      continue
    if any(patient_id.split('|')[0] == input_id for patient_id in records) :
      print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
      continue
    break  
  
  while True :
    input_name = input("Nhập tên bệnh nhân mới: ").strip().title()
    if input_name == '' :
      print ("Tên bệnh nhân không được để trống!")
      continue
    break
  input_name = input_name.replace("-" , " ")
    
  
  while True :
    input_gender = input("Nhập nhịp tim: ").strip()
    if input_gender == "" :
      print("Không đc để trống !!")
      continue
    
    try :
      input_gender = int(input_gender)
    except ValueError :
      print("Vui lòng nhập định dạng số nguyên")
      continue
    
    if input_gender <= 0 :
      print("Vui lòng nhập > 0")
      continue
    break
  
  while True :
    input_disease = input("Nhập nhiệt độ TEMP: ").strip().title()
    if input_disease == '' :
      print ("Không đc để trống!")
      continue
    
    try :
      input_disease = int(input_disease)
    except ValueError :
      print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
      continue
    
    if input_disease <= 0 :
      print("Vui lòng nhập > 0")
      continue
    break
  
  # xỷ lý logic cập nhật
  format_hr = 'HR:' + str(input_gender)
  format_temp = 'TEMP:' + str(input_disease)
  new_patient = "|".join([input_id , input_name ,format_hr, format_temp])
  
  records.append(new_patient)
  
  
  print("\nTiếp nhận ca cấp cứu mới thành công!!")

# check duplicate_id
def duplicated_id(records , patient_id) :
  for index , value in enumerate(records) :
    if patient_id == value.split('|')[0] :
      return index 
  return - 1

# hàm cập nhât
def update_vitals(patients) :
  print("--- CẬP NHẬT LẠI SINH HIỆU ---")
  while True :
    input_id = input("Nhập mã ER cần cập nhật: ").strip().upper()
    
    if input_id == "" :
      print("Mã bệnh nhân không đc để trống !!")
      continue
    break  
  
  index = duplicated_id(patients , input_id)
  
  if index == -1 :
    print(f"Không tìm thấy bệnh nhân mang mã {input_id}!")
    return
  else :
    print(f"Tìm thấy bệnh nhân: {patients[index].split('|')[1]}")
    print(f"Sinh hiệu hiện tại: {patients[index].split('|')[2] + " | " + patients[index].split('|')[3]}")
    
    while True :
      choice_son = input("""\nBạn muốn cập nhật:
1. Nhịp tim HR
2. Nhiệt độ TEMP
Chọn loại sinh hiệu:_""")
      match choice_son :
        case "1" :
            while True :
              input_gender = input("Nhập nhịp tim: ").strip()
              if input_gender == "" :
                print("Không đc để trống !!")
                continue
              
              try :
                input_gender = int(input_gender)
              except ValueError :
                print("Vui lòng nhập định dạng số nguyên")
                continue
              
              if input_gender <= 0 :
                print("Vui lòng nhập > 0")
                continue
              break
            
            format_hr = 'HR:' + str(input_gender)
            
            parts = patients[index].split("|")
            parts[2] = format_hr
            patients[index] = "|".join(parts)
            print("Cập nhật nhịp tim thành công!")
            break
        case "2" :
          while True :
            input_gender = input("Nhập nhiệt độ mới: ").strip()
            if input_gender == "" :
              print("Không đc để trống !!")
              continue
            
            try :
              input_gender = int(input_gender)
            except ValueError :
              print("Vui lòng nhập định dạng số nguyên")
              continue
            
            if input_gender <= 0 :
              print("Vui lòng nhập > 0")
              continue
            break
        
          format_hr = 'TEMP:' + str(input_gender)
          
          parts = patients[index].split("|")
          parts[3] = format_hr
          patients[index] = "|".join(parts)
          print("Cập nhật nhịp tim thành công!")
          break
        case _ :
          print("Vui lòng chọn chức năng 1 hoặc 2")
          continue
          
# hàm báo động đỏ 
def trigger_red_alert(patients):
    if not patients:
      print("Khoa cấp cứu hiện đang trống.")
      return

    dangerous_list = []

    for record in patients:
      parts = record.split("|")

      patient_id = parts[0]
      name = parts[1]
      hr_str = parts[2]    
      temp_str = parts[3]     

      hr_value = int(hr_str.split(":")[1])
      temp_value = float(temp_str.split(":")[1])

      if hr_value > 100 or temp_value >= 39.0:
          dangerous_list.append((patient_id, name, hr_value, temp_value))

    # ===== OUTPUT =====
    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    if not dangerous_list:
      print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
      print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
      return

    for i, (pid, name, hr, temp) in enumerate(dangerous_list, 1):
      print(f"{i}. [{pid}] {name:<20} | HR: {hr} bpm | TEMP: {temp} °C | CẦN XỬ LÝ KHẨN CẤP")

    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(dangerous_list)}") 
      
# Chức năng 5: Xuất viện / Chuyển khoa (Xóa hồ sơ)
def discharge_patient(patients):
  print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")

  if not patients:
    print("Khoa cấp cứu hiện đang trống.")
    return

  while True:
    input_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if input_id == "":
      print("Mã ER không được để trống!")
      continue
    break

  index_to_remove = duplicated_id(patients , input_id)
    
  if index_to_remove == -1:
    print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
    return

  # XÓA HỒ SƠ
  name_delete = patients[index_to_remove].split("|")[1]
  patients.pop(index_to_remove)

  print(f"Đã chuyển khoa thành công cho bệnh nhân {name_delete}!")
    
def main() :
  er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]

  while True :
    choice = input("""\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====
1. Bảng theo dõi bệnh nhân
2. Tiếp nhận ca cấp cứu mới
3. Cập nhật lại sinh hiệu
4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch
5. Xuất viện / Chuyển khoa
6. Thoát chương trình
=================================================
Chọn chức năng (1-6): _""")
    
    if choice.strip() == '' :
      print("   Không được để trống")
      continue
    try:
      choice = int(choice)
    except ValueError :
      print("    Vui lòng nhập số nguyên")
      continue
    
    match choice :
      case 1 :
          display_dashboard(er_patients)
      case 2 :
          add_patient(er_patients)
      case 3 :
          update_vitals(er_patients)
      case 4 :
        trigger_red_alert(er_patients)
      case 5 :
        discharge_patient(er_patients)
      case 6 :
          print("Cảm ơn bạn đã sử dụng hệ thống !")
          break
      case _ :
          print ("Vui lòng nhập lựa chọn từ 1 đến 5")
          continue
  

main()


# input : nhận vào choice lựa chọn của người dùng . các mã bệnh nhân
# output : Trả về giá trị đã đc tính toán , cập nhật , thêm , và các thông báo tương ứng với từng chức năng
# dùng while True để check các điều kiện nhập vào phải đúng . cách vòng for để tìm id tương ứng . và cách câu lệnh cập nhât , thêm mới