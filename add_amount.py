

def add_amount():
    import utils
    a=int(input("enter the amount  you want to add  :  "))
    utils.balance_amount=a+utils.total_amount
    utils.total_amount+=a
    print(f"total amount is  = {utils.total_amount} ")
    
    add={
        "type":"deposit",
        "amount":a,
        "new_balance":utils.total_amount
    }
    utils.s_history.append(add)
   
