def add_1234():
    data=r_1234()
    name=input("name")
    phone=input("phone")
    age=input("age")
    new_student={
        phone:{
            "name":name,
            "phone":phone,
            "age":age
        }
    }
    if data:
        data.update(new_student)
        w_1234(data)
    else:
        w_1234(data)
