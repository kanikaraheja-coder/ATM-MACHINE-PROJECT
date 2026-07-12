from add_amount import add_amount
from check_balance import check_balance
from withdraw_amount import withdraw_amount
from statement import statement
def password():
    chances=3
    answer=123
    while chances>0:
        print("*"*40)
        print("                ATM ")
        print("*"*40)
        pin=int(input("enter the pin  : "))
        if pin == answer:
           print("\n1. add amount")
           print("\n2. withdraw amount ")
           print("\n3. check balance ")
           print("\n4. statement ")
           print("\n5. exit")
           choice=input("enter your choice  : ")
           if choice.isdigit():
               if choice =="1": add_amount()
               elif choice =="2" : withdraw_amount()
               elif  choice =="3" : check_balance()
               elif  choice =="4" : statement() 
               elif choice =="5" :
                    print("Thank you")
                    break
               else:
                     print("invalid input")
        else:
            
            chances-=1
                 
password()                         
