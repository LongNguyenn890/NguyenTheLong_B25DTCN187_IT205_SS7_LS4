quantity = int(input('Nhap so luong phieu can xu li: '))

if quantity <= 0:
    print('So luong phieu khong hop le')
else:
     for i in range(quantity):

        print(f"\n===== PHIEU DANG KY THU {i + 1} =====")

        raw_data = input("Nhap thong tin dang ky: ")

        student_data = raw_data.split("|")

        if len(student_data) != 4:
            print("Du lieu dang ky khong hop le. Bo qua phieu nay")
            continue

        student_name = student_data[0].strip().title()

        course_name = student_data[1].strip().title()

        student_code = student_data[2].strip().upper()

        email = student_data[3].strip().lower()

        if "@" not in email:
            print("Email khong hop le. Bo qua phieu nay")
            continue

        if len(student_code) < 5:
            print("Ma hoc vien khong hop le. Bo qua phieu nay")
            continue

        course_code = course_name.upper().replace(" ", "-")

        confirmation_code = f"{student_code}_{course_code}"

        print("\n===== PHIEU DANG KY DA CHUAN HOA =====")

        print("Hoc vien:", student_name)

        print("Khoa hoc:", course_name)

        print("Ma hoc vien:", student_code)

        print("Email:", email)

        print("Ma xac nhan:", confirmation_code)