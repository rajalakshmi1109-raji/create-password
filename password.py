password=None
user=int(input("enter the digit 4 or 6:"))
if user==4:
    print("create your password(it must be in 4 digit)")
    new_password=int(input("enter your new password:"))
    confirm=int(input("enter confirm password:"))

    if new_password == confirm and 1000 <= new_password <= 9999:
        password=new_password
        print("password set succssfully")         
    elif new_password!=confirm:
        print("confirm password is wrong")   
    else:
        print("you should enter 4 digit code only")       
    
elif user==6:
         print("create your password(it must be in 6 digit)")
         new_password2=int(input("enter your new password:"))
         confirm2=int(input("enter confirm password:"))
         if new_password2==confirm2 and 100000<=new_password2 <=999999:
             password=new_password2
             print("password set succsefully")
         elif new_password2 !=confirm2:
             print("confirm password is wrong")
         else:
            print("the digit should be 6")    
else:
        print("invalid input,digit should be 4 or 6")
    

# login page 
if password is not None:
 for x in range(1,6):
    a=int(input("enter your password:"))
    if password==a:
        print("succsefully login!:)")
        break 
    else:
        print("password is wrong")
 else:        
  print("so many attempts, try again later")        
    
    
                
        
              
       