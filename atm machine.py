print("WELCOME TO ATM \n")
balance = float(input("Kindly Deposit First"))
if balance <1000:
    print("minimum depisit is 1000")

else:
        print("Deposit Sucessful !! \n\n" )

command = int(input("Press 1 for withdrawl\n" \
"Press 2 for check balance \n" \
"Press 3 for deposit\n"))

if command==1:
    withdrawl_amt = int(input("Input withdrawl Amount"))

    if withdrawl_amt >= balance:
            print("insufficient Balance")

    else:
        balance = balance - withdrawl_amt
        print("Your balance : ",balance) 
elif command==2:
     print("Your Balance is ",balance)

elif command==3:
      deposit = int(input("Enter deposit amount"))
      if deposit<0:
            print("Enter a valid amount") 
      else:
            print("Your Balance is : ",balance)           

