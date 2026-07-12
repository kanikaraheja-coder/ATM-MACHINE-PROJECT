
import utils
def withdraw_amount():
    u_input=int(input("enter the amount you want to withdraw  : "))
    if u_input<= utils.total_amount:
        utils.balance_amount=utils.total_amount-u_input
        utils.total_amount-=u_input
        print(f"{u_input}  has been withdrawn successfully ")
        withdraw={
        "type":"withdraw",
        "amount":u_input,
        "new_balance":utils.balance_amount
    }
        utils.s_history.append(withdraw)
   

    else:
        print("you have entered the amount exceeding the total amount your account have")    
        
    
  
   
