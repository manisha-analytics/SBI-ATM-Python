print("WELLCOME TO SBI ATM")
saving_account_password="manisha1999"
saving_account_balance=200000
current_account_password="v_manisha1999"
current_account_balance=300000


while True:
    print("\nenter 1 for saving account ")
    print("enter 2 for current account ")
    print("enter 0 to exit ")
    enter_account_type = int(input("enter number for account selection: "))

    if enter_account_type ==1:
        print("enter 3 for withdraw " )
        print("enter 4 for deposite")
        select_trnsaction =int(input("enter  3 or 4 "))
      
        if select_trnsaction==3:
            print("your selecting withdraw")
            print("do you want withdraw enter detiles below")
            print("don't want withdraw enter *")
            enter_password_or_go_back=input("enter password or * ")
            if enter_password_or_go_back==saving_account_password:
                print("min withdraw amount is 100 and max limt for 50000") 
                enter_amount=int(input("enter amount : "))
                if enter_amount>=100 and enter_amount<=50000:
                    if enter_amount<=saving_account_balance :
                        print("collect your amount")
                        print("you want balance check please enter # ")
                        for_balance_check="#"
                        enter_for_balance_check= input("enter value")
                        if enter_for_balance_check==for_balance_check:
                            print(f"current balance is,{saving_account_balance-enter_amount} ")
                       
                         
                    else:
                        print("account does'nt have  suffecent balance : ")
                else:  
                    print("enter 100 to 50000 only ")
     
            elif  enter_password_or_go_back=="*":
                print("withdraw cancled : ")
            else:
                print("password is incorrect")
               
                    
        elif select_trnsaction==4:
            print("your selecting deposite ")
            print("are you want contine please enter details below")
            print("don't want to deposite enter @ ")
            enter_dpassword_or_go_back=input("enter password or @")
            if enter_dpassword_or_go_back==saving_account_password:
                enter_damount=int (input("enter amount for deposite"))
                if enter_damount>=500 and enter_damount<=200000:
                    print(" amount deposited ")
                    print(" do you want balace check  please enter $")
                    enter_key=input("enter $ for balace ckeck")
                    if enter_key=="$":
                        print(f"total balce is {enter_damount+saving_account_balance}")
                                 
                   
                else:
                    print("please 500 to 200000 deposite limt for your account ")
     
            elif enter_dpassword_or_go_back=="@":
                print("deposite cancled : ")
            else:
                print("thanks for visiting : ")
                
                         
             
        else:
            print("thanks for visiting : ")
         
    elif enter_account_type ==2:
        print("enter 3 for withdraw " )
        print("enter 4 for deposite")
        select_trnsaction =int(input("enter  3 or 4 "))
               
        if select_trnsaction==3:
            print("your selecting withdraw")
            print("do you want withdraw enter detiles below")
            print("don't want withdraw enter *")
            enter_password_or_go_back=input("enter password or * ")
            if enter_password_or_go_back==current_account_password:
                print("min withdraw amount is 100 and max limt for 50000") 
                enter_amount=int (input("enter amount : "))
                if enter_amount>=1000 and enter_amount<=500000:
                    if enter_amount<=current_account_balance :
                        print("collect your amount : ")
                        print("you want balance check please enter #  : ")
                        for_balance_check="#"
                        enter_for_balance_check= input("enter value")
                        if enter_for_balance_check==for_balance_check:
                            print(f"current balance is,{current_account_balance-enter_amount} ")
                        
                                  
                    else:
                        print("account does'nt have  suffecent balance :   ")
                else:  
                    print("enter 1000 to 500000 only  : ")
            elif enter_password_or_go_back=="*":
                print("withdraw cancled :")
            else:
                print("password is incoorect : ")

              

           
                
                             
        elif select_trnsaction==4:
            print("your selecting deposite ")
            print("are you want contine please enter details below")
            print("don't want to deposite enter @ ")
            enter_dpassword_or_go_back=input("enter password or @")
            if enter_dpassword_or_go_back==current_account_password:
                enter_damount=int (input("enter amount for deposite"))
                if enter_damount>=5000 and enter_damount<=2000000:
                    print(" amount deposited ")
                    print(" do you want balace check  please enter $")
                    enter_key=input("enter $ for balace ckeck")
                    if enter_key=="$":
                        print(f"total balce is {enter_damount+current_account_balance}")
                                          
                    
                else:
                    print("please 5000 to 2000000 deposite limt for your account : ")
                    
              
        else:
            exit()
             
            
                                  
                      
                                 
        
        
     
     
     
     
      
 
 
    
       
        