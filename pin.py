# 3 attempts
# ask for pin 3 times

my_lst=list(range(1,4))
attempts=3
for i in my_lst:
    pin=input('Enter your pin: ')
    correct_pin='2434'
    if pin==correct_pin:
        print('Access granted')
        break
    else:
        remaining_att=attempts-i
        if remaining_att>0:
            print(f'wrong pin try again {remaining_att} attempts remaining')
        else:
            print('Account Blocked')