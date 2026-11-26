#함수선언부
def ticket_price(age, is_member=False, youth_discount=0.1, member_discount=0.2):
    discount = 0
    if is_member and age <= 19:
        discount = max(youth_discount, member_discount)
    elif is_member:
        discount = member_discount
    elif age <= 19:
        discount = youth_discount
    else:
        discount = 0
    final_price = int(base_price * (1 - discount))
    return final_price

#함수사용
base_price = int(input("티켓 기본 가격을 입력하세요:"))
user_age = int(input("나이를 입력하세요: "))
membership=input("멤버십 회원입니까? (y/n): ")
if membership =='y':
    is_member = True
else:
    is_member = False
price = ticket_price(user_age, is_member=is_member)
print(price)