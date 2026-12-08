print("TINY TAILS CAFE  |Version 1.0 |Date :-15 June , 2025")
print("      WELCOME TO THE WORLD OF ")
print("               TINY TAILS CAFE               ")
print("Your Pet Favourite Place For Treats & Tips")
print(" Who's entering TINY TAILS CAFE today?")
print("CAFE OWNER :- Manage treats , tails , and more !")
print("PET LOVER:- Explore menus & pamper your pup!")
import pymysql as msc
mydb=msc.connect(host='localhost' , user = 'root' , password='akansha2008' , database='tinytailscafe_db')
cur=mydb.cursor()
def mainmenu():
    print(" ENTER [1] TO VISIT OWNER INTERFACE")
    print("ENTER [2] TO VISIT CUSTOMER INTERFACE")
    print("ENTER [3] TO EXIT ")
mainmenu()
while True:
    choice=input("Enter your choice to continue further :-")
    if choice in [ '1' , '2' , '3']:
        print("Wonderful , we got your choice")
        break
    else:
        print(" Invalid input . RETRY")
if choice == '1':
    print(" PLEASE VERIFY YOURSELF AS OWNER BY FILLING THE NECESSARY DETAILS GIVEN BELOW")
    print(" AUTHENTICATION REQUIRED. Menus unlock only for verified owner identity")
    print("LET'S BEGIN THE AUTHENTICATION PROCESS")
    print(" You can try for maximum 5 times. If correct details are entered , then you can access further menus .........otherwise , automatically you will exit the program")
    for i in range (0,5):
        try:
             name=input("Enter your name (1st letter capital):-")
             password = input(" Enter password:-")
        except ValueError:
            print("Enter appropriate details")
        except TypeError:
            print("Enter name using letter and password a proper 5 digit code")
        q="Select * from authdet"
        cur.execute(q)
        for i in cur:
            print("VERIFICATION PROCESS")
        if i[0] == name and i[1] == password:
            print(" You have entered correct name and password.")
            print(" OWNER ACCESS GRANTED. WELCOME TO TINY TAILS CAFE CONTROL HUB . LET'S KEEP THOSE TAILS WAGGING AND ORDERS ROLLING ")
            break
        else:
            print("INVALID DETAILS ENTERED . RETRY")
    else:
        print("VERIFICATION FAILED AFTER MULTIPLE ATTEMPTS .EXITING THE PROGRAM................................")
        exit()
    print(" NAVIGATE YOUR DASHBOARD -----> MANAGE WITH EASE")
    print(" ENTER THE NUMBER MENTIONED WITH MENU TO ACCESS IT")
    print( "1] STAFF DETAILS :- Empowering efficient workforce management ")
    print("2] CUSTOMER DETAILS :- Customer insights at your fingertips")
    print("3] DOG DETAILS:- Meet your beloved canine companions")
    print("4] THE HUNGRY HOUND:- Edit , Update & Perfect your food menu anytime")
    print("5] FUR BABY FASHION:- Edit and update dog accessories effortlessly at Tiny Tails Cafe")
    print("6] DONATIONS:- Monitor contributions")
    print("7] REVIEWS & SUGGESTIONS :- Read the feedback collected")
    print("8] EXIT : Logging OUT!!!!!")
    try:
         x=int(input("Enter your choice:-"))
    except ValueError:
        print(" ENTER INTEGERS ONLY !!!!!!!!!!!!!!!")
    except TypeError:
        print("INPUTTED ERROR IS INVALID")
    else:
        if x == 1:
            print(" WELCOME TO STAFF DASHBOARD - YOUR TEAM AT A GLANCE")
            print(" What do you want to do ?")
            print(" Enter 1 to view staff details ")
            print (" Enter 2 to add a new staff member ")
            print(" Enter 3 to update details of existing staff member")
            print("Enter 4 to remove a staff member")
            print(" Enter 5 to exit")
            try:
                y=int(input(" Enter choice :-"))
            except ValueError:
                print(" Appropriate value to be inputted")
            except TypeError:
                print(" Enter integers only")
            else:
                print(" STAFF INFORMATION DISPLAYED : ORGANIZED & UP - TO - DATE")
                if  y == 1:
                    u="Select * from staff_details "
                    cur.execute(u)
                    data=cur.fetchall()
                    print ('Name' , '\t','Age', '\t','Phone Number' , '\t', 'Shift', '\t' , 'Address' , '\t', 'Post', '\t' , 'Salary' ,'\t', 'Employee ID')
                    for i in data:
                        print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] )
                elif y==2 :
                    print(" IT'S AWESOME TO WELCOME A NEW MEMBER IN OUR TINY TAILS FAMILY")
                    print("Enter details of the new joinee")
                    try:
                        x=int(input("Enter number of new staff memebers joined"))
                        for i in range (0,x):
                            name=input("Enter the name :-")
                            age=int(input("Enter age ;-"))
                            phno=input("Enter phone number")
                            shift=input("Enter shift:-")
                            post=input("Enter designation of the employee:-")
                            salary=input("Enter salary;- ")
                            address=input("Enter address:-")
                            empid=input("Enter employee ID:-")
                            query= "insert into staff_details values ('{}',{},'{}','{}','{}','{}','{}','{}')".format(name,age,phno,shift,address,post,salary,empid)
                            cur.execute(query)
                            mydb.commit()
                    except ValueError:
                        print(" Enter appropriate data")
                    except TypeError:
                        print(" Inputted data is invalid ")
                    else:
                        print("Data added successfully")
                        print("Here are revised employee details")
                        u="Select * from staff_details "
                        cur.execute(u)
                        data=cur.fetchall()
                        print ('Name' , '\t','Age', '\t','Phone Number' , '\t', 'Shift', '\t' , 'Address' , '\t', 'Post', '\t' , 'Salary' ,'\t', 'Employee ID')
                        for i in data:
                            print(i)    
                elif y==3:
                    print("ACCESSING STAFF MANAGEMENT SECTION. READY TO UPDATE DETAILS")
                    try:
                        print("PLEASE ENTER NUMBER LESS THAN 6 BECAUSE CURRENTLY THERE ARE 5 EMPLOYEES WORKING AT THE WPORKPLACE WHERE  SOFTWARE IS DEPLOYED ")
                        z=int(input("Enter the number of staff members whose details you wanna change:-"))
                    except ValueError:
                        print(" NUMBERS ACCEPTABLE ONLY")
                    except TypeError:
                        print(" INPUTTED INFORMATION IS INVALID")
                    else:
                        if z<6:
                            print("ALL SET ! GO AHEAD AND ENTER NEW DETAILS ")
                            for i in range(0 , int(z)):
                                try:
                                    while True:
                                        n=input("Enter employee ID of staff member")
                                        q="Select Emplid from staff_details"
                                        cur.execute (q)
                                        data=cur.fetchall()
                                        if (n, ) in data:
                                            print("STAFF MEMBER FOUND")
                                            a=int(input("Enter updated age of  employee :-"))
                                            pn=input("Enter updated phone number:-")
                                            sh=input("Enter changed shift of the employee:-")
                                            de=input("Enter new designation of the employee:-")
                                            sal=input("Enter updated salary of the employee:-")
                                            ad=input("Enter new address:-")
                                            quer="update staff_details set age={} , phno='{}' , shift='{}', post='{}' , salary='{}' , address='{}' where name='{}' ".format(a,pn ,sh,de,sal,ad,n)
                                            cur.execute(quer)
                                            mydb.commit()
                                            print("DETAILS UPDATED SUCCESSFULLY")
                                            break
                                except ValueError:
                                    print("ENTER INPUT IN  CORRECT FORMAT")
                                except TypeError:
                                    print("OOPS!!!!!!!!!!!! MISMATCHED INPUT ENTERED")
                                except KeyboardInterrupt:
                                    print("OPERATION MANUALLY INTERRUPTED. OPERATION ABORTED")
                                except EOFError:
                                    print("YOU MISSED AN ENTRY .........ENTRY NOT ENTERED WHERE REQUIRED ")   
                            print("HERE'S THE UPDATED RECORD")
                            u="Select * from staff_details "
                            l=cur.execute(u)
                            dat=cur.fetchall()
                            print ('Name' , '\t','Age', '\t','Phone Number' , '\t', 'Shift', '\t' , 'Address' , '\t', 'Post', '\t' , 'Salary' ,'\t', 'Employee ID')
                            for i in dat:
                                print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] )    
                elif y==4:
                    print("TIME TO SAY GOODBYE! WHO'S LEAVING THE CREW TODAY")
                    print("PLEASE ENTER THE NAME OF THE CREW MEMBER TO BE REMOVED FROM STAFF DETAILS")
                    print("PLEASE ENTER A VALUE LESS THAN 6 BECAUSE RIGHT NOW ONLY 5 EMPLOYEES ARE WORKING AT THE PLACE WHERE THE PROGRAM IS DEPLOYED")
                    try:
                        u=int(input("Enter number of staff members to be removed:-"))
                    except ValueError:
                        print(" NUMBERS ACCEPTABLE ONLY")
                    except TypeError:
                        print("INPUT MISMATCHED ENTERED")
                    else:
                        if u<6:
                            for i in range ( 0 , u):
                                try:
                                    while True:
                                        gh="select emplid from staff_details"
                                        dat=cur.fetchall()
                                        cur.execute(gh)
                                        x=input(" Enter employee id of employee who is to be removed from staff list:-")
                                        if (x,) in dat:
                                            print("Staff member found......DELETING IN PROCESS")
                                            q="Delete from staff_details where name='{}' ".format(x)
                                            cur.execute(q)
                                            mydb.commit()
                                            print(" DETAILS REMOVED SUCCESSFULLY")
                                            break
                                except ValueError:
                                    print(" OOPS.....! THAT DOESN'T SEEM WRITE . PLEASE ENTER A VALID INPUT")
                                except TypeError:
                                    print("INPUT TYPE MISMATCHED")
                                except IndexError:
                                    print("NUMBER ENTERED IS OUT OF RANGE")   
                        u="Select * from staff_details "
                        l=cur.execute(u)
                        data=cur.fetchall()
                        print ('Name' , '\t','Age', '\t','Phone Number' , '\t', 'Shift', '\t' , 'Address' , '\t', 'Post', '\t' , 'Salary' ,'\t', 'Employee ID')
                        for i in data:
                            print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] )
                        print(" WISHING THE ONE'S WHO LEFT BEST FOR THEIR JOURNEY AHEAD")
                elif y==5:
                    print(" YOU WISH TO EXIT THE PRPGRAM , MY DEAR MAJESTY...................WISH GRANTED!!!!!!!!!!!!!!!!!!!!!! ")
                    exit()
        elif x==2:
            print("WELCOME TO THE CUSTOMER DETAILS MENU")
            print("HERE YOU CAN ADD CUSTOMERS , UPDATE THEIR DETAILS AND SEARRCH THEM BY NAME")
            print("---------------------------------------------------------------------------------------------")
            print(" PRESS 1 TO VIEW CUSTOMER DETAILS")
            print("PRESS 2 TO SEARCH CUSTOMER DETAILS BY NAME")
            print("PRESS 3 TO ADD NEW CUSTOMERS")
            print("PRESS 4 TO UPDATE CUSTOMER DETAILS")
            print("PRESS 5 TO EXIT")
            print("-------------------------------------------------------------------------------------------")
            try:
                c=int(input("Enter your choice"))
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            except ValueError:
                print("OOPS!!!!!!!!!!!! THAT DOESN'T LOOK RIGHT ENTER VALID INPUT")
            else:
                if c==1:
                    print("NAME" ,'\t' , "AGE" , '\t' , "GENDER" , '\t' , "PHONE NUMBER" ,'\t' , "PET PARENTS" , '\t' , "NAME OF PET" , '\t' , "BREED" , '\t' , "LAST PURCHASE AMOUNT" , '\t' , "CUSTOMER_ID")
                    q="Select * from customer_details"
                    cur.execute(q)
                    data=cur.fetchall()
                    for i in data:
                        print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] , '\t' , i[8] )
                elif c==2:
                    try:
                        print("PLEASE ENTER A NUMBER LESS THAN 8 BECAUSE CURRENTLY THERE ARE 8 CUSTOMERS AT THE PLACE WHERE IT IS DEPLOYED")
                        u=int(input("Enter number of customers you wanna search by customer id:-"))
                    except ValueError:
                        print("ENTER VALID INPUT")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    else:
                        if u<8:
                            for i in range(0, u):
                                while True:
                                    n=input("Enter customer ID of the customer:-")
                                    q="Select cust_ID from customer_details"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    print(data)
                                    if (n,) in data:
                                        print("NAME" ,'\t' , "AGE" , '\t' , "GENDER" , '\t' , "PHONE NUMBER" ,'\t' , "PET PARENTS" , '\t' , "NAME OF PET" , '\t' , "BREED" , '\t' , "LAST PURCHASE AMOUNT" , '\t' , "CUSTOMER_ID")
                                        q="Select * from customer_details where cust_id = '{}' " .format(n)
                                        cur.execute(q)
                                        data=cur.fetchall()
                                        for i in data:
                                            print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] , '\t' , i[8] )
                                        break
                                    else:
                                        print("CUSTOMER NOT FOUND")
                elif c==3:
                    print("========ADD CUSTOMER MENU============")
                    print("TIME TO ADD A NEW CUSTOMER WHO LOVES PUPS AS MUCH AS WE DO!")
                    print("PLEASE FILL IN THE DETAILS TO PROCEED................")
                    try:
                        z=int(input("Enter number of new customers to be added:-"))
                        for i in range (0,z):
                            while True:
                                e=input("Enter customer id  of our new customer:-")
                                q="Select cust_Id from customer_details"
                                cur.execute(q)
                                data=cur.fetchall()
                                if (e,) in data:
                                    print("CUSTOMER EXISTS")
                                elif (e,) not in data:
                                    nm=input("Enter name :-")
                                    age=int(input("Enter age:-"))
                                    gendr=input("Enter gender:-")
                                    phno=input("Enter phone number:-")
                                    pp=input(" Are you a pet parent(YES/NO):-")
                                    pn=input("If yes , whats your pet name ( IN CASE OF NO , TYPE NULL):-")
                                    brd=input("Enter pet breed:-")
                                    lpa=int(input("Enter last purchasing amount:-"))
                                    q="Insert into customer_details values ('{}',{},'{}','{}','{}','{}','{}',{},'{}')" .format(nm,age,gendr,phno,pp,pn,brd,lpa,e)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                else:
                                    print("INVALID INFORMATION SHARED")
                    except ValueError:
                        print("INVALID VALUE ENTERED")
                    except TypeError:
                        print("UNEXPECTED DATA TYPE ENCOUNTERED")
                    except EOFError:
                        print("PLEASE ENSURE ALL REQUIRED INFORMATION IS FILLED")
                    except KeyboardInterrupt:
                        print("PROCESS INTERRUPTED  BY USER")
                    else:
                        print("DETAILS ADDED SUCCESSFULLY")
                        print("NAME" ,'\t' , "AGE" , '\t' , "GENDER" , '\t' , "PHONE NUMBER" ,'\t' , "PET PARENTS" , '\t' , "NAME OF PET" , '\t' , "BREED" , '\t' , "LAST PURCHASE AMOUNT" , '\t' , "CUSTOMER_ID")
                        q="Select * from customer_details"
                        cur.execute(q)
                        data=cur.fetchall()
                        for i in data:
                            print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] , '\t' , i[8] )
                elif c==4:
                    print("-------------------UPDATING CUSTOMER INFORMATION-------------")
                    print("TIME TO UPDATE SOME PAW - SOME DETAILS")
                    try:
                        t=int(input("Enter number of customers whose details is to be changed"))
                        for i in range(0,t):
                            while True:
                                j=input("Enter customer id of customer whose details is to be changed:-")
                                q="select cust_id from customer_details"
                                cur.execute(q)
                                data=cur.fetchall()
                                if (j,) in data:
                                    print("CUSTOMER FOUND SUCCESSFULLY")
                                    g=int(input("Enter updated age of customer:_"))
                                    phnum=input("Enter updated phone number:-")
                                    ppr=input("Is he / she still a pet parent??")
                                    pnm=input("Enter name of his / her new pet:-")
                                    ptb=input("Enter breed of new pet:-")
                                    lpuramt=input("Enter last purchase amount:-")
                                    q="update customer_details set age='{}' , phno='{}' , pet_parent='{}', pet_name='{}' , breed='{}' , last_purchase_amount={} where cust_ID ='{}' ".format(g,phnum,ppr,pnm,ptb,lpuramt,j)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                else:
                                    print("CUSTOMER NOT FOUND")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("MISMATCHED DATA TYPE FOUND")
                    except EOFError:
                        print("LOOKS LIKE YOU MISSED AN ENTRY!!!!!!!!!!!!!!!!!!!!!!!!!")
                    except IndexError:
                        print("NUMBER ENTERED IS OUT OF RANGE")
                    else:
                        print("NAME" ,'\t' , "AGE" , '\t' , "GENDER" , '\t' , "PHONE NUMBER" ,'\t' , "PET PARENTS" , '\t' , "NAME OF PET" , '\t' , "BREED" , '\t' , "LAST PURCHASE AMOUNT" , '\t' , "CUSTOMER_ID")
                        q="Select * from customer_details"
                        cur.execute(q)
                        data=cur.fetchall()
                        for i in data:
                            print(i[0] ,'\t' , i[1] , '\t' , i[2] ,'\t' , i[3], '\t' , i[4] , '\t' , i[5] , '\t' , i[6] ,'\t' , i[7] , '\t' , i[8] )
                elif c==5:
                    print("-----------------------------------------------------")
                    print("--------EXITING SUCCESSFULLY-------------")
                    print("---------------------------------------------------")
                    exit()
        elif x==3:
            print("WOOF!!!!!!!!!!!!!! HERE'S A TAIL WAGGING UPDATE FROM OUR PLAY AREA")
            print("THIS MENU CONTAINS  THE DETAILS OF DOGS AVAILABLE IN PET AREA & ALSO UP FOR ADOPTION")
            print(" THIS MENU FACILITATES THE FOLLOWING OPERATIONS:")
            print("PRESS 1 TO VIEW DOG PROFILES")
            print("PRESS 2 TO ADD MORE FUR BABIES")
            print("PRESS 3 TO UPDATE THEIR INFORMATION")
            print("PRESS 4 TO REMOVE THEIR PROFILES , IN CASE THEY DIED")
            print("PRESS 5 TO EXIT")
            try:
                ch=int(input("Enter your choice:-"))
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            except ValueError:
                print("INVALID INPUT ENTERED")
            else:
                if ch==1:
                    print("|||||||||||||||||||||||HERE ARE THE DETAILS OF FUR BABIES||||||||||||||||||||||||||||||")
                    print("NAME" ,'\t', "AGE [IN YRS]",'\t', "GENDER",'\t' , "BREED",'\t' , "COLOR", '\t', "VACCINATION STATUS",'\t', "ADOPTION STATUS" , "DOG ID ")
                    q="Select * from dog_details"
                    cur.execute(q)
                    data=cur.fetchall()
                    for i in data:
                        print(i[0],'\t',i[1],'\t',i[2],'\t',i[3],'\t',i[4],'\t',i[5],'\t',i[6], '\t' ,i[7])
                elif ch==2:
                    print("INITIATING DOG REGISTRATION.......................")
                    print("IT'S MOMENT TO WELCOME OUR NEW MEMBERS IN TINY TAILS CAFE FAMILY")
                    print("PLEASE ENTER THE DETAILS GIVEN BELOW TO REGISTER THE NEW DOG(S) IN THE LIST")
                    try:
                        f=int(input("Enter number of new dog to be added:-"))
                        for i in range(0,f):
                            while True:
                                m=input("Enter dog ID of the dog:-")
                                q="Select dog_id from dog_details"
                                cur.execute(q)
                                data=cur.fetchall()
                                if (m,) not in data:
                                    l=int(input("Enter his age:-"))
                                    o=input("Enter his gender:-")
                                    y=input("Enter his breed:-")
                                    cr=input("Enter his color:-")
                                    vc=input("Enter vaccination status:-")
                                    adp=input("Enter adoption status:-")
                                    nm=input("Enter name:-")
                                    q="insert into dog_details values= ('{}',{},'{}','{}','{}','{}','{}','{}') " .format(nm,l,o,y,cr,vc,adp,m)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                elif (m,) in data:
                                    print("ALREADY A MEMBER OF TINY TAILS CAFE")
                                else:
                                       print("Invalid information entered")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    except KeyboardInterrupt:
                        print("OPERATION ABORTED MANUALLY")
                    except EOFError:
                        print("YOU MISSED AN IMPORTANT ENTRY")
                    else:
                        print("NAME" ,'\t', "AGE [IN YRS]",'\t', "GENDER",'\t' , "BREED",'\t' , "COLOR", '\t', "VACCINATION STATUS",'\t', "ADOPTION STATUS" , "DOG ID")
                        q="Select * from dog_details"
                        cur.execute(q)
                        data=cur.fetchall()
                        for i in data:
                            print(i[0],'\t',i[1],'\t',i[2],'\t',i[3],'\t',i[4],'\t',i[5],'\t',i[6], '\t' ,i[7])       
                elif ch==3:
                    print("TIME TO GIVE OUR FURRY FRIENDS A PAW-SOME PROFILE UPDATE!!!!!!!")
                    print("PLEASE PROVIDE UPDATED INFORMATION OF THE DOGS.............")
                    try:
                        g=int(input("Enter number of dogs whose details is to be changed:-"))
                        for i in range(0,g):
                            while True:
                                nm=input("Enter ID of dog whose details is to be changed:-")
                                q="Select dog_id from dog_details"
                                cur.execute(q)
                                data=cur.fetchall()
                                if (nm,) in data:
                                    print("DOG FOUND SUCCESSFULLY..................")
                                    p=input("Enter updated age:-")
                                    q="update dog_details set age={} where dog_id='{}' ".format(p,q)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                elif (nm,) not in data:
                                    print("DOG NOT FOUND ...........")
                                else:
                                    print("INVALID INFORMATION ENTERED")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT MISMATCHED")
                    else:
                        print("NAME" ,'\t', "AGE",'\t', "GENDER ",'\t' , "BREED" ,'\t', "COLOR", '\t' , "VACCINATION STATUS",'\t', "ADOPTION STATAUS", '\t' , "DOG ID")
                        q="Select * from dog_details"
                        cur.execute(q)
                        data=cur.fetchall()
                        for i in data:
                            print(i[0],'\t',i[1],'\t',i[2],'\t',i[3],'\t',i[4],'\t',i[5],'\t',i[6], '\t' ,i[7])
                elif ch==4:
                    print("<<<<<<<<<<<<<<<<<<<<YOU HAVE ENTERED REMOVE DOG DETAILS MENU>>>>>>>>>>>>>>>>>>>>>>>>")
                    print("<<<<<<<<<<<<<<<<<<<<<TIME TO SAY GOODBYE TO OUR FURRY FRIENDS>>>>>>>>>>>>>>>>>>>>>>>>>>")
                    print("<<<<<<<<<<<<<<<<<<<<ENTER NAME OF DOG[S] WHO IS/ARE TO BE REMOVED>>>>>>>>>>>>>>>>>>>>>")
                    try:
                        ui=int(input("Enter number of dogs who is to be removed:-"))
                        for i in range(0,ui):
                            while True:
                                bh=input("Enter ID of dog:-")
                                q="select dog_id from dog_details"
                                cur.execute(q)
                                data=cur.fetchall()
                                if (bh,) in data:
                                    q="delete from dog_details where dog_id='{}' ".format(bh)
                                    cur.execute(q)
                                    mydb.commit()
                                    print("DOG FOUND SUCCESSFULLY.............")
                                    print("DELETION IN PROCESS............")
                                    break
                                elif (bh,) not in data:
                                    print("DOG NOT FOUND!!!!!!!!!!!!!!!!!!")
                                else:
                                    print("INVALID INFORMATION ENTERED")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    except EOFError:
                        print("YOUMISSED AN ENTRY")
                    except KeyboardInterrupt:
                        print("OPERATION ABORTED MANUALLY")
                    else:
                        print("NAME" ,'\t', "AGE [IN YRS]",'\t', "GENDER",'\t' , "BREED",'\t' , "COLOR", '\t', "VACCINATION STATUS",'\t', "ADOPTION STATUS" , "DOG ID")
                        q="Select * from dog_details"
                        cur.execute(q)
                        data=cur.fetchall()
                        for i in data:
                            print(i[0],'\t',i[1],'\t',i[2],'\t',i[3],'\t',i[4],'\t',i[5],'\t',i[6], '\t' ,i[7])
                elif ch==5:
                    print("SEE YOU SOON AT TINY TAILS CAFE. STAY PAW-SITIVE")
                    print("..........<<<<<<<<<<EXITING>>>>>>>>>>>>>>.....................")
                    exit()
        elif x==4:
            print("WELCOME TO THE HUNGRY HOUND SECTION")
            print("YOU CAN PERFORM THE FOLLOWING OPERATIONS:-")
            print("PRESS 1 TO VIEW FOOD MENU.")
            print("PRESS 2 TO ADD NEW FOOD ITEMS")
            print("PRESS 3 TO UPDATE DETAILS OF A FOOD ITEM")
            print("PRESS 4 TO REMOVE A FOOD ITEM")
            print("PRESS 5 TO EXIT")
            try:
                yu=int(input("Enter your choice:-"))
            except ValueError:
                print("INVALID INPUT ENTERED")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            else:
                if yu == 1:
                    print(" HERE IS YOUR FOOD MENU")
                    q="Select * from food_menu"
                    cur.execute(q)
                    data=cur.fetchall()
                    print("DISHES" , '\t' , "PRICE")
                    for i in data:
                        print(i[0] , '\t' , i[1])
                    qu="Select * from drink_menu"
                    cur.execute(qu)
                    dat=cur.fetchall()
                    print("DRINKS" , '\t' , "PRICE")
                    for i in dat:
                        print(i[0] , '\t' , i[1])
                elif yu == 2:
                    print("WHOA!!!!!!!!!!!! YOU WANNA ADD A NEW FOOD ITEM TO THE MENU")
                    print("<<<<<<<<<<<<<<<<<THAT'S AMAZING>>>>>>>>>>>>>>>>>>>>>>>>>>>")
                    try:
                        c=int(input("Enter the number of new dishes/drinks to be added:-"))
                        for i in range(0,c):
                            while True:
                                nd=input("Is it a dish?")
                                if nd=="YES" or nd=="Yes" or nd=="yes":
                                    print("Checking if it's already present.............")
                                    nr=input("Enter name of dish:-")
                                    q="Select food from food_menu"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (nr,) not in data:
                                        print("Stella , you are geting  more &  more innovative day by day")
                                        np=int(input("Enter price of new dish:-"))
                                        q="insert into food_menu values ( '{}' , {} )" .format(nr , np)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (nr,) in data:
                                        print("It's already a part of our menu. Sorry , we can register it again")
                                elif nd=="NO" or nd=="No" or nd =="no":
                                    ndrink=input("Enter the name of new drink:-")
                                    q="Select drink from drink_menu"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (ndrink,) not in data:
                                        print("Stella , you are geting  more &  more innovative day by day")
                                        np=int(input("Enter price of new drink:-"))
                                        q="insert into drink_menu values ('{}' , {} )" .format(ndrink , np)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (ndrink,) in data:
                                        print("Drink already exists in our menu")
                                    else:
                                        print("Invalid input entered")
                                else:
                                    print("Invalid information entered")
                    except ValueError:
                        print("INCORRECT INPUT RECEIVED")
                    except TypeError:
                        print("INCORRECT INPUT TYPE RECEIVED")
                    else:
                        q="Select * from food_menu"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("DISHES" , '\t' , "PRICE")
                        for i in data:
                            print(i[0] , '\t' , i[1])
                        qu="Select * from drink_menu"
                        cur.execute(qu)
                        dat=cur.fetchall()
                        print("DRINKS" , '\t' , "PRICE")
                        for i in dat:
                            print(i[0] , '\t' , i[1])
                elif yu==3:
                    print("LET'S GIVE THE MENU A MAKEOVER")
                    print("YOU'RE NOW UPDATING TO KEEP YOUR CAFE FRESH AND TAIL WAGGINGLY DELICIOUS")
                    print("WHETHER IT'S NAME CHANGE OR A NEW TWIST IN THE RECIPE , EVERY DETAILS MATTERS FOR OUR FOODIE")
                    try:
                        xs=int(input("Enter number of dishes/ drinks to be modified:-"))
                        for i in range ( 0, xs):
                            while True:
                                print(" PRESS 1 IF IT'S A DISH")
                                print("PRESS 2 IF IT'S A DRINK")
                                g=int(input("ENTER YOUR CHOICE:-"))
                                if g== 1:
                                    cty=input("Enter name of dish which is to be modified:-")
                                    q="Select food from food_menu"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (cty,) in data:
                                        newpp=int(input("Enter updated price of dish:-"))
                                        q="Update food_menu set  Cost = {} where food='{}' ".format(newpp , cty)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (cty,) not in data:
                                        print("DISH NOT FOUND")
                                    else:
                                        print("INVALID INFORMATION ENTERED")
                                elif g == 2:
                                    nname=input("Enter name of drink whose details is to be modified:-")
                                    q="Select drink from drink_menu"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (nname,)  in data:
                                        npp=int(input("Enter updated price:-"))
                                        q="update drink_menu set cost={} where drink='{}' ".format(npp , nname)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (nname ,) not in data :
                                        print("DRINK NOT FOUND")
                                else:
                                    print("INVALID INFORMATION ENTERED")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    else:
                        q="Select * from food_menu"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("DISHES" , '\t' , "PRICE")
                        for i in data:
                            print(i[0] , '\t' , i[1])
                        qu="Select * from drink_menu"
                        cur.execute(qu)
                        dat=cur.fetchall()
                        print("DRINKS" , '\t' , "PRICE")
                        for i in dat:
                            print(i[0] , '\t' , i[1])
                elif yu == 4:
                    print("TIME TO RETIRE A RECIPE")
                    print("LET'S REMOVE THE SELECTED DISH & KEEPS THE MENU FRESH & FUN")
                    try:
                        ty=int(input("Enter  number of dishes/drinks to be deleted:-"))
                        for i in range(0,ty):
                            while True:
                                print("TAP 1 IF YOU WANT TO REMOVE A DISH")
                                print("TAP 2 IF YOU WANT TO REMOVE A DRINK")
                                gy=int(input("Enter your choice:-"))
                                if gy == 1:
                                    u=input("Enter name of dish to be removed:-")
                                    q="Select food from food_menu"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (u,)  in data:
                                        print("DISH FOUND SUCCESSFULLY")
                                        q="Delete from food_menu where food='{}' " .format(u)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (u,) not in data:
                                        print("DISH NOT FOUND")
                                    else:
                                        print("INVALID INFORMATION ENTERED")
                                elif gy==2:
                                    j=input("Enter name of drink to be removed")
                                    q="Select drink from drink_menu"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (j,)  in data:
                                        print("DRINK FOUND SUCCESSFULLY")
                                        q="Delete from food_menu where food='{}' " .format(j)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (j,) not in data:
                                        print("DRINK NOT FOUND")
                                    else:
                                        print("INVALID INFORMATION ENTERED")
                    except ValueError:
                        print("INVALID VALUE ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    else:
                        q="Select * from food_menu"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("DISHES" , '\t' , "PRICE")
                        for i in data:
                            print(i[0] , '\t' , i[1])
                        qu="Select * from drink_menu"
                        cur.execute(qu)
                        dat=cur.fetchall()
                        print("DRINKS" , '\t' , "PRICE")
                        for i in dat:
                            print(i[0] , '\t' , i[1])
                elif y==5:
                    print("EXITING THE PROGRAM")
                    print("THANKS FOR VISITING")
                    exit()
                else:
                    print("INVALID INFORMATION ENTERED")
        elif x== 5:
            print("WELCOME TO FUR BABY FASHION- WHERE STYLE MEETS PAWS!")
            print("TIME TO PAMPER THOSE FUR BABIES WITH THE CUTEST COLLARS, TOYS,& FASHION FINDS")
            print("TAP 1 TO VIEW")
            print("TAP 2 TO ADD")
            print("TAP 3 TO UPDATE")
            print (" TAP 4 FOR 'OUT OF STOCK'")
            print("TAP 5 TO EXIT")
            try:
                wed=int(input("Enter your choice"))
            except ValueError:
                print("INVALID INPUT ENCOUNTERED!")
            except TypeError:
                print("WE WERE EXPECTING A NUMBER , BUT YOU ENTERED SOMETHING ELSE")
            else:
                if wed==1:
                    q="select* from cloth_section"
                    cur.execute(q)
                    data=cur.fetchall()
                    print("DRESSING", '\t' ,"COLOR" , '\t', "PRICE")
                    for i in ( data):
                        print( i[0], '\t' , i[1] , '\t' , i[2])
                    q="select* from accessory_section"
                    cur.execute(q)
                    data=cur.fetchall()
                    print("ACCESSORIES", '\t', "COLOR" ,'\t', "PRICE")
                    for j in (data):
                        print( j[0], '\t' , j[1] , '\t', j[2])
                    q="select* from packet_food_section"
                    cur.execute(q)
                    data=cur.fetchall()
                    print(" PACKET FOOD ", '\t', " QUANTITY", '\t' , "PRICE")
                    for k in data:
                        print(k[0], '\t' , k[1], '\t' ,  k[2])
                elif wed==2:
                    print("WHOA!!!!!!!! WE HAVE SOMETHING NEW TO BE ADDED TO OUR FURRY WARDROBES")
                    try:
                        vh=int(input("Enter number of items to be added:-"))
                        print(" PRESS 56 TO MAKE ADDITION  IN CLOTHING SECTION")
                        print("PRESS 22 TO MAKE ADDITION IN ACCESSORY SECTION")
                        print("PRESS 98 TO MAKE ADDITION IN PACKET DOG FOOD SECTION")
                        for i in range(0,vh):
                            ch=int(input("Enter your choice"))
                            while True:
                                if ch == 56:
                                    ut=input("Enter name of item")
                                    q="select* from cloth_section"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (ut,) not in data:
                                        print(" CLOTHING SECTION IS OPENED")
                                        print(" PLEASE MAKE THE ADDITION")
                                        uc=input("Enter color of item:-")
                                        up=int(input("Enter price of item:-"))
                                        q="insert into cloth_section values ('{}' , '{}' , {}) ".format(ut,uc,up)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (ut,) in data:
                                        print("ITEM ALREADY EXISTS")
                                    else:
                                        print("INVALID INFORMATION ENTERED")
                                elif ch == 22:
                                    mj=input("Enter name of item:")
                                    q="select* from accessory_section"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (mj,) not in data:
                                        print("ACCESSORY SECTION OPENING")
                                        mc=input("Enter color :-")
                                        mp=int(input("Enter price:-"))
                                        q="insert into accessory_section values ('{}' , '{}' ,{}) " .format(mj , mc , mp)
                                        cur.execute(q)
                                        mydb.commit()
                                        break
                                    elif (mj,) in data:
                                        print("ITEM ALREADY EXISTS")
                                    else:
                                        print("INVALID INFORMATION  ENTERED")
                                elif ch==98:
                                    print("FOOD SECTION OPENING")
                                    uh=input("Enter name of new food item :-")
                                    q="select* from packet_food_section"
                                    cur.execute(q)
                                    data=cur.fetchall()
                                    if (uh ,) not in data:
                                        qw=input("Enter quantity of item :-")
                                        po=int(input("Enter price:-"))
                                        q="insert into packet_food_section values('{}' , '{}' , {})" .format(uh,qw,po)
                                        cur.execute(q)
                                        mydb.commit()   
                                        break
                                    elif (uh,) in data:
                                        print("ITEM ALREADY EXISTS")
                                    else:
                                        print("INVALID INFORMATION ADDED")
                                else:
                                    print("INVALID INFORMATION ADDED")
                                    break
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    else:
                        q="select* from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("DRESSING", '\t' ,"COLOR" , '\t', "PRICE")
                        for i in ( data):
                            print( i[0], '\t' , i[1] , '\t' , i[2])
                        q= "select* from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("ACCESSORIES", '\t', "COLOR" ,'\t', "PRICE")
                        for j in (data):
                            print( j[0], '\t' , j[1] , '\t', j[2])
                        q="select* from packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print(" PACKET FOOD ", '\t', " QUANTITY", '\t' , "PRICE")
                        for k in data:
                            print( k[0], '\t' , k[1] , '\t', k[2])
                elif wed ==3:
                    print("UPDATING FUR-TASTIC FASHION! PLEASE ENTER THE UPDATED DETAILS OF THE ITEM")
                    try:
                        num=int(input("Enter number of items whose details is to be changed:-"))
                        for i in range(0, num):
                            while True:
                                itnm=input("Enter name of item whose details is to be changed:-")
                                q="select cloth_name from cloth_section"
                                cur.execute(q)
                                data=cur.fetchall()
                                qu="select accessory_name from accessory_section"
                                cur.execute(qu)
                                mata=cur.fetchall()
                                quer="select packet_food_name from packet_food_section"
                                cur.execute(quer)
                                gata=cur.fetchall()
                                if (itnm,) in data :
                                    print("WE RECOGNISED IT AS A PART OF CLOTHING SECTION")
                                    print("PLEASE ENTER THE UPDATED DETAILS")
                                    updclr=input("Enter updated color:-")
                                    updpr=int(input("Enter updated price:-"))
                                    q="update cloth_section set color='{}' , price={} where cloth_name='{}' " .format(updclr , updpr , itnm)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                elif (itnm,) in mata:
                                    print("WE RECOGNISED IT AS A PART OF ACCESSORY SECTION")
                                    print("PLEASE ENTER UPDATED DETAILS OFTHE ITEMS")
                                    nwclr=input("Enter updated color:-")
                                    nwpr=int(input("Enter updated price:-"))
                                    q="update accessory_section set color='{}' , price={}  where accessory_name='{}' " .format(nwclr , nwpr, itnm)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                elif (itnm,) in gata:
                                    print("WE RECOGNISED IT AS A PART OF FOOD SECTION")
                                    print("PLEASE ENTER THE UPDATED DETAILS")
                                    nqty=input("Enter updated quantity")
                                    ucst=int(input("Enter updated price:-"))
                                    q="update packet_food_section set quantity='{}' , price={} where packet_food_name='{}' " .format(nqty,ucst , itnm)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                else:
                                    print("ITEM IS NOT A PART OF FUR BABY FASHION")
                    except ValueError:
                        print("INVALID VALUE INPUTTED IN PRICE SECTION")
                    except TypeError:
                        print("OOPS!!!!!!!!!!!!!!!!!! INPUT TYPE MISMATCHED")
                    except EOFError:
                        print("YOU MISSED AN ENTRY")
                    else:
                        q="select* from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("DRESSING", '\t' ,"COLOR" , '\t', "PRICE")
                        for i in ( data):
                            print( i[0], '\t' , i[1] , '\t' , i[2])
                        q="select* from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("ACCESSORIES", '\t', "COLOR" ,'\t', "PRICE")
                        for j in (data):
                            print( j[0], '\t' , j[1] , '\t', j[2])
                        q="select* from packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print(" PACKET FOOD ", '\t', " QUANTITY", '\t' , "PRICE")
                        for k in data:
                            print( k[0], '\t' , k[1] , '\t', k[2])
                elif wed == 4:
                    print(" TIME TO CLEAN UP! REMOVE ITEMS THAT ARE CURRENTLY OUT OF STOCK")
                    print("PLEASE ENTER THE NUMBER OF ITEM(S) TO BE REMOVED FROM FUR BABY FASHION")
                    uy=int(input("Enter number of items to be removed:-"))
                    try:
                        for i in range(0 , uy):
                            while True:
                                jh=input("Enter name of item to be removed :-")
                                q="select cloth_name from cloth_section"
                                cur.execute(q)
                                data=cur.fetchall()
                                qu="select accessory_name from accessory_section"
                                cur.execute(qu)
                                mata=cur.fetchall()
                                quer="select packet_food_name from packet_food_section"
                                cur.execute(quer)
                                gata=cur.fetchall()
                                if (jh,) in data:
                                    print("OUR CLOTHING SECTION NEEDS REFILLING.........REMOVING THE ITEM")
                                    q="delete from cloth_section where cloth_name='{}' ".format(jh)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                elif ( jh,) in mata:
                                    print(" ACCESSORY SECTION NEEDS REFILLING...............REMOVING THE ITEM")
                                    q="delete from accessory_section where accessory_name='{}' ".format(jh)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                elif (jh,) in gata:
                                    print("FOOD SECTION NEEDS REFILLING.............................REMOVING THE ITEM")
                                    q="delete from packet_food_section where packet_food_name='{}' ".format(jh)
                                    cur.execute(q)
                                    mydb.commit()
                                    break
                                else:
                                    print("ITEM NOT FOUND IN FUR BABY SECTION")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    else:
                        q="select* from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("DRESSING", '\t' ,"COLOR" , '\t', "PRICE")
                        for i in ( data):
                            print( i[0], '\t' , i[1] , '\t' , i[2])
                        q="select* from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print("ACCESSORIES", '\t', "COLOR" ,'\t', "PRICE")
                        for j in (data):
                            print( j[0], '\t' , j[1] , '\t', j[2])
                        q="select* from packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        print(" PACKET FOOD ", '\t', " QUANTITY", '\t' , "PRICE")
                        for k in data:
                            print( k[0], '\t' , k[1] , '\t', k[2])
                elif wed == 5:
                    print(" <<<<<<<<<<<<<<<<<<THANKS FOR VISITING>>>>>>>>>>>>>>>>>>>>>>>>>>")
                    print("<<<<<<<<<<<<<<<<<<<<<TINY TAILS CAFE>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
                    exit()
                else:
                    print("INVALID INPUT ENTERED")
        elif x == 6:
            print("WELCOME TO THE DONATIONS SECTION - TRACK , MANAGE & CELEBRATE  THE GENEROUS CONTRIBUTIONS OF TINY TAILS CAFE")
            print("HERE'S A RECORD OF DONATIONS RECEIVED TO SUPPORT OUR RESCUED FURRY COMPANIONS. EVERY DOLLAR COUNTS.")
            print("DONATORS" , '\t' , "DONATION")
            q="select * from donors_details"
            cur.execute(q)
            sata=cur.fetchall()
            for i in sata:
                print(i[0] , '\t' , i[1])
            print("WE HAVE INCORPORATED A NEW FEATURE TO ADD DONATORS")
            print("IF YOU WANT TO ADD NEW DONATORS TYPE 'YES ' , ELSE TYPE 'NO'")
            try:
                cg=input("Wanna add new donators?")
                if cg == " yes" or cg =="YES" or cg == "Yes":
                    print("WOW , THAT'S AMAZING")
                    gj=int(input("Enter number of new donators to be added:-"))
                    for i in range ( 0 , gj):
                        d=input("Enter name :")
                        a=int(input("Enter amount donated"))
                        q="insert into donors_details values( '{}' , {})" .format(d,a)
                        cur.execute(q)
                        mydb.commit()
                elif cg=="NO" or cg== "no" or cg=="No":
                    print("THANKS FOR VISITING")
                else:
                    print("INVALID INPUT ENTERED. ONLY YES/ NO IS ACCEPTABLE")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            except ValueError:
                print("INVALID INPUT ENTERED")
            else:
                print("OPENING PAWS FOR A PURPOSE IN A WHIILE")
                print("DONATORS ADDED SUCCESSFULLY , IF ADDED . ELSE PREVIOUS LIST WILL  BE SHOWN")
                print("DONATORS" , '\t', "AMOUNT DONATED")
                q="select * from donors_details"
                cur.execute(q)
                sata=cur.fetchall()
                for i in sata:
                    print(i[0] , '\t' , i[1])
        elif x == 7:
            print("WELCOME TO THE REVIEWS & SUGGESTION :- VIEW WHAT OUR CUSTOMER SAYS ABOUT TINY TAILS CAFE")
            print("<<<<<REVIEWS>>>> ")
            print("{{{{{{{{{{{{{{{{{  &  }}}}}}}}}}}}}}}}}}}}}}}}}")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<< SUGGESTIONS  >>>>>>>>>>>>>>>>>>>>>>>")
            q="select * from reviews_suggestions"
            cur.execute(q)
            data=cur.fetchall()
            for i in data:
                print(i[0] ,'\t' , i[1])
            print("WAG WORTHY REVIEWS FETCHED !!!!!!!!!!!! THESE TAIL WAGGINGS REVIEWS ARE HERE TO BOOST YOUR SPIRITS!! KEEP SERVING SMILES AND SNUGGLES")
        elif x == 8:
            print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<EXITING OWNER'S MENU>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<THANKING YOU FOR TAKING CARE OF OUR TAILS>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<SEE YOU SOON , AND KEEP SPREADING FUR HAPPINESS>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
            exit()
        else:
            print(" OOPS!! WRONG CHOICE. MENU OPTIONS ARE NUMBERED FROM 1 TO 8 . PLEASE TRY AGAIN WIOTH A RIGHT CHOICE")
elif choice == '2':
    print(" <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<WELCOME TO TINY TAILS CAFE CUSTOMER MENU>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print("<<<<<<<<<<<<EXPLORE OUR PAW-SOME OPTIONS FROM DELICIOUS TREATS TO STYLISH PET FASHION>>>>>>>>>>>>>>>>>>>>>>>")
    print("<<<<<<<<<<<<<<<<<SIT . STAY . SCROLL . ENJOY YOUR VISIT FROM THE COMFORT OF YOUR HOME>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    print("{{{{{{{{{{{{{{{{{{{{ HELLO , FELLOW PET LOVER !!!! WE ARE TAIL WAGGING HAPPY TO HAVE YOU HERE }}}}}}}}}}}}}}}}}}}}}}}")
    print("{{{{{{{{{{{{{{{{{{{{{{{{{ FROM BROWSING AMAZING FOOD OPTIONS TO LATEST PET FASHION}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}")
    print("{{{{{{{{{{{{{{{{{{{{{{{{{{{{WE HAVE MADE IT JUST ONE PAW CLICK AWAY FROM YOU}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}}")
    print(" _______________________________________________HERE WHAT ALL YOU CAN DO_____________________________________________________________")
    print("###########################PRESS THE NUMBERS MENTIONED WITH MENUS TO ACCESS THEM################################")
    print("1] VIEW CAFE PROFILE--------->WHERE EVERY SIP MEETS A SMILE")
    print("2]VIEW FOOD MENU & ORDER NOW -------------->SAVOR THE FLAVOUR WITH 'HUNGRY HOUNDS'")
    print("3]EXPLORE FUR BABY FASHION & SHOP TODAY--------->PAW-STIVITELY CHIC: SHOP FOR YOUR FURRY FRIEND")
    print("4]ADOPT A FURRY SOULMATE ----------> ADOPT , DON'T SHOP : GIVE A LOVING HOME TO WAITING PUP")
    print("5] BIRTHDAY GREETINGS------------> CREATE BIRTHDAY GREETINGS FOR YOUR FURRY FRIENDS")
    print("6]HEALTH TIPS ---------> GET AMAZING HEALTH TIPS FOR YOUR FUR BABY")
    print("7]PAWS FOR A PURPOSE------------>DONATE TODAY, SAVE A TOMORROW")
    print("8]YOUR INPUT COUNTS-----------> HELP US PAW- FECT OUR SERVICE")
    print("9]EXIT---------> JOIN OUR PACK. STAY CONNECTED FOR MORE")
    try:
        cc=int(input("Enter which domain you wanna enter to scroll new things:-"))
    except TypeError:
        print(" TYPE ERROR: PLEASE ENSURE YOUR INPUT MATCHES THE REQUIRED TYPE")
    except ValueError:
        print(" INVALID INPUT ENTERED")
    else:
        if cc == 1:
            print("STEP INTO OUR COZY WORLD & LET THE AROMA GUIDE YOU")
            print("<<<<<<<<<<<<ABOUT TINY TAILS CAFE>>>>>>>>>>>>>>>>>>>")
            print(" Welcome to Tiny Tails Cafe - where every sip , every bite , and every bark brings joy!")
            print("We're not just a cafe---> we are a celebration of paws , people & pure happiness . Designed specially for pet lovers , our cafe lets you dine , relax , and shop while your furry friend enjoys just as much as you do!!!!!!!!!")
            print("<<<<<<<<<<<<<<<<<<<OUR STORY>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("WHATS MAKES US EXTRA SPECIAL?")
            print("Its the TINY TAILS CAFE SOFTWARE --> the heartbeat behind everything we do.This smart system powers the cafe , making your experience smooth and delightful whether you're visiting in person or browsing from home")
            print("<<<<<<<<<<<<<<<<<VISIT US>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("LOCATION:- 123 Pet Lane, Petville")
            print("OPENING HOURS:- Monday to Friday :- 8 am - 8pm & Saturday to Sunday :- 9 am - 9 pm")
            print("Contact Us:- 555-738-2233")
            print("<<<<<<<<<<<<<<<<<<<<AT THE CAFE>>>>>>>>>>>>>>>>>>>>>>")
            print("Check out our food menu only in THE HUNGRY HOUNDS")
            print(" Explore the latest pet outfits at FUR  BABY FASHION")
            print("Automated greeting cards for pets on BIRTHDAYS & helpful HEALTH TIPS too")
            print("Give FEEDBACK or just scroll & smile at all the cuteness")
            print("<<<<<<<<<<<<<<<<<<MEET OUR FURRY FRIENDS>>>>>>>>>>>>>>>>>>>>>")
            print("Tiny Tails cafe is not just a cafe which is serving a cup of coffee - we're serving compassion!! In our play area , meet our furry friends available for adoption . Spend time with them , relieve stress , and maybe even find your new BFF")
            print("Whether you're cuddled up on your couch or visiting with your canine companion . Tiny Tails Cafe is always just a tap away")
            print("Because here the love is real ............. and the tail never stops wagging")
        elif cc == 2:
            print(" WELCOME TO THE HUNGRY HOUNDS ")
            print("WHERE EVERY BITE IS A TAIL WAGGING DELIGHT")
            print("EXPLORE  OUR PAW LICKING MENU CRAFTED WITH LOVE")
            print("FROM CRUCHY TREATS TO WHOLESOME MEALS ------> EVERYTHING HERE IS PAW - SITIVELY PERFECT")
            print("LET'S DIG IN")
            print(" <<<<<<<<<<<<<<<<<<<<<<<<<<<< MENU >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            q="Select * from food_menu"
            cur.execute(q)
            data=cur.fetchall()
            print("DISHES" , '\t' , "PRICE")
            for i in data:
                print(i[0] , '\t' , i[1])
            qu="Select * from drink_menu"
            cur.execute(qu)
            dat=cur.fetchall()
            print("DRINKS" , '\t' , "PRICE")
            for i in dat:
                print(i[0] , '\t' , i[1])
            try:
                print("PLEASE PLACE YOUR ORDER HERE")
                print(" WHAT DO YOU WANT TO ORDER?")
                print(" PRESS 1 FOR ONLY DISHES")
                print("PRESS 2 FOR ONLY DRINKS")
                print("PRESS 3 FOR ORDERING BOTH DISHES AND DRINKS")
                print("PRESS 4 FOR ORDERING NOTHING")
                cb=int(input("Enter your choice:-"))
                lfood=[]
                lquan=[]
                lp=[]
                if cb == 1:
                    numoder=int(input("How many dishes do you wanna order:-"))
                    for i in range ( 0, numoder):
                        while True:
                            forder= input(" Enter name of dish which you wanna order:-")
                            quantty=int(input("Enter quantity as well"))
                            lquan.append(quantty)
                            q="select food from food_menu"
                            cur.execute(q)
                            data=cur.fetchall()
                            bill=0
                            if (forder,) in data:
                                print(" YOU HAD A AMAZING TASTE")
                                lfood.append(forder)
                                q="select cost from food_menu where food='{}' " .format(forder)
                                cur.execute(q)
                                data=cur.fetchall()
                                lp.append(data[0][0])
                                break
                            else:
                                print(" DISH NOT FOUND IN MENU , MAYBE YOU ENTERED SOMETHING WRONG")
                elif cb == 2:
                    numoder=int(input("How many drinks do you wanna order:-"))
                    for i in range( 0 , numoder):
                        while True:
                            drnkorder=input ("Enter name of drink to be ordered:-")
                            quntty=int(input("Enter quantity as well:-"))
                            q="select drink from drink_menu"
                            lquan.append(quntty)
                            cur.execute(q)
                            data=cur.fetchall()
                            if (drnkorder,) in data:
                                lfood.append(drnkorder)
                                print(" YOU HAD A AMAZING TASTE")
                                q="select cost from drink_menu where drink='{}' " .format(drnkorder)
                                cur.execute(q)
                                data=cur.fetchall()
                                lp.append(data[0][0])
                                break
                            else:
                                print("DRINK NOT FOUND")
                elif cb ==3:
                    numorder=int(input("How many dishes you wanna order?"))
                    ddorder=int(input("How many drinks do you wanna order:-"))
                    for i in range ( 0 , numorder):
                        while True:
                            fo=input("Enter name of dish to be ordered:-")
                            qyu=int(input("Enter quantity as well:_"))
                            lquan.append(qyu)
                            q="select food from food_menu"
                            cur.execute(q)
                            data=cur.fetchall()
                            bill=0
                            if (fo,) in data:
                                lfood.append(fo)
                                print(" YOU HAD A AMAZING TASTE")
                                q="select cost from food_menu where food='{}' " .format(fo)
                                cur.execute(q)
                                data=cur.fetchall()
                                lp.append(data[0][0])
                                break
                            else:
                                print(" DISH NOT FOUND IN MENU , MAYBE YOU ENTERED SOMETHING WRONG")
                    for i in range ( 0 , ddorder):
                       while True:
                           do=input("Enter name of drink to be ordered:-")
                           qtty=int(input(" Enter quantity as well "))
                           lquan.append(qtty)
                           q="select drink from drink_menu"
                           cur.execute(q)
                           data=cur.fetchall()
                           if (do,) in data:
                               lfood.append(do)
                               print(" YOU HAD A AMAZING TASTE")
                               q="select cost from drink_menu where drink='{}' " .format(do)
                               cur.execute(q)
                               data=cur.fetchall()
                               lp.append(data[0][0])
                               break
                elif cb == 4:
                    print("NO WORRIES , WE'RE JUST HAPPY YOU STOPPED BY")
                    print("FEEL FREE TO EXPLORE ANYTIME , THE TAIL KEEPS WAGGING AND THE FOOD KEEPS TEMPTING")
                else:
                    print("OOPS YOU MADE A MISTAKE , YOU ENTERED WRONG NUMBER CODE")
            except ValueError:
                print(" INVALID INPUT ENTERED")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            except IndexError:
                print(" THE ITEM YOU ENTERED IS NOT IN OUR MENU")
            else:
                print("<<<<<<<<<<<<<<<<<<<<<<BILL>>>>>>>>>>>>>>>>>>>>>>>")
                print("FOOD ORDERED" , '\t', "QUANTITY ORDERED",'\t' , "PRICE")
                billcalculated= 0
                for i in range (0 , len(lp)):
                    print ( lfood[i], '\t' , lquan[i] , '\t', lp[i])
                    lc= lquan[i] * lp[i]
                    billcalculated= billcalculated+lc
                print("THE NET TOTAL OF YOUR BILL IS ONLY $ " , billcalculated)
                print(" THANKS FOR SHOPPING!!!!!!!!")
        elif cc== 3:
            print("WELCOME TO FUR BABY FASHION")
            print("UNLEASH THE STYLE IN YOUR FURRY FRIENDS WITH OUR ADORABLE OUTFITS & TRENDY ACCESSORIES!!!!!!!")
            print("FROM COZY HOODIES TO PARTY READY BOWS WE HAVE GOT SOMETHING PAW - SOME FOR EVERY PUP")
            print("TAP , SCROLL AND DRESS YOUR PET IN CUTENESS OVERLOAD")
            q="select* from cloth_section"
            cur.execute(q)
            data=cur.fetchall()
            print("DRESSING", '\t' ,"COLOR" , '\t', "PRICE")
            for i in ( data):
                print( i[0], '\t' , i[1] , '\t' , i[2])
            print("NOTE:- ALL ITEMS ARE AVAILABLE IN GIVEN SIZES AND PRICES")
            q="select* from accessory_section"
            cur.execute(q)
            data=cur.fetchall()
            print("ACCESSORIES", '\t', "COLOR" ,'\t', "PRICE")
            for j in (data):
                print( j[0], '\t' , j[1] , '\t', j[2])
            print("NOTE:- ALL ITEMS ARE AVAILABLE IN GIVEN SIZES AND PRICES")
            q="select* from packet_food_section"
            cur.execute(q)
            data=cur.fetchall()
            print(" PACKET FOOD ", '\t', " QUANTITY", '\t' , "PRICE")
            for k in data:
                print( k[0], '\t' , k[1] , '\t', k[2])
            print("ALL ITEMS ARE AVAILABKE IN GIVEN QUANTITY AND PRICES")
            print(" PRESS 1 TO SHOP CLOTHES ONLY")
            print(" PRESS 2 TO SHOP ACCESSORIES ONLY")
            print("PRESS 3 TO BUY DOG'S PACKET FOOD ONLY")
            print(" PRESS 4 TO BUY BOTH CLOTHES AND ACCESSORIES")
            print("PRESS 5 TO BUY BOTH ACCESSORIES AND DOG PACKET FOOD")
            print("PRESS 6 TO BUYBOTH CLOTHES AND DOG'S PACKET FOOD")
            print("PRESS 7 TO BUY ALL THESE COMMODITIES")
            print("PRESS 8 TO BUY NONE OF THE ABOVE")
            print("------EASY RETURNS ARE AVAILABLE , IN CASE OF ENQUIRY , VISIT THE STORE----------")
            lsh=[]
            lb=[]
            lq=[]
            try:
                xyz=int(input("Enter your choice:-"))
                if xyz == 1:
                    gh=int(input(" Enter number of clothes you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select cloth_name from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from cloth_section where cloth_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 2:
                    gh=int(input(" Enter number of accessories you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select accessory_name from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from accessory_section where accessory_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 3:
                    gh=int(input(" Enter number of packet food you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select packet_food_name from packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from packet_food_section where packet_food_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 4:
                    gh=int(input(" Enter number of clothes you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select cloth_name from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from cloth_section where cloth_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                    kl=int(input(" Enter number of accessories you wanna buy:-"))
                    for i in range ( 0 , kl):
                        q="Select accessory_name from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from accessory_section where accessory_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 5:
                    gh=int(input(" Enter number of packet food you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select packet_food_name from  packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from packet_food_section where packet_food_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                    kl=int(input(" Enter number of accessories you wanna buy:-"))
                    for i in range ( 0 , kl):
                        q="Select accessory_name from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from accessory_section where accessory_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 6:
                    gh=int(input(" Enter number of packet food you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select packet_food_name from  packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from packet_food_section where packet_food_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                    kl=int(input(" Enter number of cloth you wanna buy:-"))
                    for i in range ( 0 , kl):
                        q="Select cloth_name from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from cloth_section where cloth_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 7:
                    gh=int(input(" Enter number of clothes you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select cloth_name from cloth_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from cloth_section where cloth_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                    gh=int(input(" Enter number of accessory you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select accessory_name from accessory_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from accessory_section where accessory_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                    gh=int(input(" Enter number of packet food you wanna buy:-"))
                    for i in range ( 0 , gh):
                        q="Select packet_food_name from packet_food_section"
                        cur.execute(q)
                        data=cur.fetchall()
                        while True:
                            shp=input("Enter name of item to be bought:-")
                            if (shp,) in data:
                                lsh.append(shp)
                                gy=int(input("Enter quantity of the item:-"))
                                lq.append(gy)
                                q="select price from packet_food_section where packet_food_name ='{}' ".format(shp)
                                cur.execute(q)
                                data=cur.fetchall()
                                lb.append(data[0][0])
                                break
                            else:
                                print("ITEM NOT FOUND")
                elif xyz == 8 :
                    print("WE HOPE YOUR ENJOYED BROWSING THROUGH OUR MARVELLOUS WARDROBE COLECTION . EVEN IF YOU DIDN'T SHOP TODAY, WE'D LOVE TO SEE YOU SOON, YOUR FUR BABAY DESERVES THE BEST")
                else:
                    print(" PLEASE ENTER NUMBER ONLY IN BETWEEN 1 TO 8 . NO OTHER NUMBER IS ACCEPTABLE")
            except ValueError:
                print("INVALID INPUT ENTERED")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            else:
                print("YOUR ORDER IS SUCCESSFULLY PLACED")
                print("HERE'S YOUR BILL ")
                print("ORDERED ITEM " , '\t' , "QTTY" , '\t' , "PRICE" )
                bill=0
                for i in range( 0 , len(lq)):
                    print( lsh[i] , '\t' , lq[i] , '\t' , lb[i])
                    cg=lq[i] * lb[i]
                    bill=bill+cg
                print(" NET CALCULATED BILL IS ONLY $" , bill)
        elif cc == 4:
            print("WELCOME TO THE ADOPTATION DOGS CORNER")
            print("Here you'll meet lovable tails wagging for a second chance")
            print("Explore stories of resilience , loyalty ad unconditional love")
            print("ADOPT , DON'T SHOP -------> GIVE A FUR EVER HOME TODAY")
            print("|||||||||||||||||||||||HERE ARE THE DETAILS OF FUR BABIES||||||||||||||||||||||||||||||")
            print("NAME" ,'\t', "AGE [IN YRS]",'\t', "GENDER",'\t' , "BREED",'\t' , "COLOR", '\t', "VACCINATION STATUS",'\t', "ADOPTION STATUS" , "DOG ID ")
            q="Select * from dog_details"
            cur.execute(q)
            data=cur.fetchall()
            for i in data:
                print(i[0],'\t',i[1],'\t',i[2],'\t',i[3],'\t',i[4],'\t',i[5],'\t',i[6], '\t' ,i[7])
            try:
                print(" GIVE CHOICE IN TERMS OF YES OR NO")
                uh= input(" Do you wanna adopt a fur baby ")
                if uh == "YES" or uh == "Yes" or uh == "yes":
                    print("WE ARE DELIGHTED TO HAVE YOU HERE")
                    yg=int(input("Enter number of dogs you want to adopt:-"))
                    for i in range ( 0 , yg):
                        while True:
                            dgnm=input("Enter name of dog you wanna adopt:-")
                            q="select name from dog_details"
                            cur.execute(q)
                            data=cur.fetchall()
                            q="select name,adoption_status from dog_details "
                            cur.execute(q)
                            mata=cur.fetchall()
                            we=input("Do you agree to our terms & conditions:")
                            if (dgnm,) in data:
                                print(" DOG FOUND RESPECTIVELY")
                                for i in mata:
                                    if i[0]== dgnm and i[1]=="No":
                                        print( dgnm , " is waiting for a generous shelter.")
                                        print("<<<<<<<<<<<<<<<<<<<<<ADOPTATION TERMS & CONDITION >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
                                        print("AGE REQUIREMENT:- Adopter should actually be of 18 years or older")
                                        print("STABLE RESIDENCE:- Adopter should have stable residence")
                                        print("FINANCIAL STABILITY :- You have bring proof of your income and ability to afford food , vet care , grooming , emergencies etc")
                                        print("LIFESTYLE COMPATIBILITY:- Adopter must possess time and energy to exercise , train and bond with dog ")
                                        print("FAMILY APPROVAL:- All family members should agree to the adoption")
                                        print("EXISTING PETS:- Vaccinated anbd Compatible")
                                        print(" KNOWLEDGE AND EXPERIENCE :- Prior pet experience is a must or consult a dog specialist for behavioral analysis")
                                        print("COMMITMENT :- Adopter must be willing to make a 10 - 15 year lifelong commitment")
                                        if we == "YES" or "Yes" or "yes":
                                            print("YOU ARE AN ELIGIBLE ADOPTER")
                                            print("DOCUMENTATION REQUIRED:-")
                                            print("1] Aadhar Card / Voter ID / Passport / Driver License")
                                            print("2]Confirms identity and age ( 18+)")
                                            print("3] Utility bill/ Rent agreement / House ownership documents")
                                            print("4] Salary Slip & Bank Statement")
                                            print("5] Your photograph")
                                            print("6] Print out of filled adoptation form given below for physical record")
                                            print("7] Certificate from a dog specilist or vet details of existing pet")
                                            print(" HEALTH AND SAFETY REQUIREMENTS:-")
                                            print("1] REGULAR VETERINARY CHECK")
                                            print("2] VACCI NATIONS AND DEWORMING")
                                            print("3]SPRAYING / NEUTERING")
                                            print("4]PROPER TRAINING AND SOCIALIZATION")
                                            print("PROCESS REQUIREMENTS")
                                            print("HOME VISIT ")
                                            print("ADOPTATION FORM AND A QURESTIONNAIRE")
                                            print("REFERENCE CHECKS OR VET CONTACT")
                                            print("ADOPTATION FEE")
                                            print(" PLEASE FILL THE DETAILS GIVEN BELOW ")
                                            nm=input("Enter your name:-")
                                            age=input("Enter your age :-")
                                            gendr=input("Enter gender:-")
                                            occ=input("Enter occupation:-")
                                            connum=input("Enter contact number:-")
                                            emid=input("Enter email id:-")
                                            readd=input("Enter residence address:-")
                                            treadd=input("Enter type of residence [ OWNER / RENTED] ")
                                            perm=input("Do you have landlord's permission to keep a pet [ YES / NO / NOT APPLICABLE]")
                                            famnum=int(input("Enter number of family members:-"))
                                            approval = input("Do all family member give their approval to adopt a pet:-")
                                            petnum=int(input("Enter number of existing pets"))
                                            pvac=input("Are your current pets vaccinated:")
                                            vacnm=input("Name and contact details of veterinarian :-")
                                            ra=input("Enter reason of adoptation:-")
                                            fc=input("Are you financially capable of handling food , grooming , vet and emergency :-")
                                            uj=input(" Do you agree to not to abandon the dog without  informing Tiny Tails Cafe:-")
                                            q="insert into adopter_details values ('{}',{}, '{}','{}','{}','{}','{}','{}','{}',{},'{}',{},'{}','{}','{}','{}','{}')" .format(nm,age,gendr,occ,connum,emid,readd,treadd,perm,famnum,approval,petnum,pvac,vacnm,ra,fc,uj)
                                            cur.execute(q)
                                            mydb.commit()
                                        print("<<<<<<<<<<<<<<HERE'S YOUR ADOPTATION FORM>>>>>>>>>>>>>>>>>>>>>")
                                        print("BRING A OFFLINE LINE OF IT FOR OWNER CONFIRMATION ON APPLIED FORM")
                                        q="select * from adopter_details"
                                        cur.execute(q)
                                        data=cur.fetchall()
                                        print("NAME OF ADOPTER :-" , nm)
                                        print("AGE OF ADOPTER :-" , age)
                                        print("GENDER OF ADOPTER :-" , gendr)
                                        print("OCCUPATION OF ADOPTER:-" ,occ)
                                        print("CONTACT NUMBER OF ADOPTER:-" , connum)
                                        print("EMAIL ID OF ADOPTER:-" , emid)
                                        print(" RESIDENTIAL ADDRESS OF ADOPTER:-" ,readd)
                                        print("TYPE OF RESIDENCE IS :-" , treadd)
                                        print("DO ADOPTER HAVE LANDLORD PERMISSION TO KEEP A PET:-", perm)
                                        print("NUMBER OF FAMILY MEMBERS OF ADOPTER:-" , famnum)
                                        print("DO ALL FAILY MEMBERS OF ADOPTER HAVE PERMISSION:-" , approval)
                                        print("NUMBER OF EXISTING PETS:-" , petnum)
                                        print("ARE CURRENT PETS VACCINATED:-" , pvac)
                                        print("NAME AND CONTACT DETAILS OF VETERINARIAN:-" , vacnm)
                                        print("REASON OF ADOPTATION :-" , ra)
                                        print("IS ADOPTER FINANCIALLY CAPABLE OF PET EXPENSES:-" , fc)
                                        print("DO ADOPTER AGREE TO NOT TO ABANDON DOG WITHOUT INFORMING TINY TAILS CAFE" , uj)
                                        break
                                    elif we == "NO" or  we=="no" or we== "No":
                                        print("Thank you . According to the policies of our organisation , we cant let you adopt any dog without ageeing our T &C")
                                        break
                                    else:
                                        print("INVALID INFORMATION ENTERED")
                                else:
                                    print("INVALID INFORMATION ENTERED")
                            else:
                                print("INVALID INFORMATION ENTERED")
            except TypeError:
                print("OBJECT TYPE MISMATCHED")
            except ValueError:
                print("ONLY TEXT ALLOWED...........NO NUMBERS OR SPECIAL CHARACTERS")
            else:
                print("THANKS FOR VISITING")
        elif cc== 5:
            print("LET'S CELEBRATE SOME FURRY BIRTHDAYS!")
            print("TIME TO END TAIL WAGGING WISHES!!!!")
            print("GENERATING PAWSOME BIRTHDAY GREETINGS..........")
            print("EVERY PUP DESERVES A SPECIAL BIRTHDAY CHEER")
            print("WELCOME TO BIRTHDAY GREETINGS CORNERS")
            import random
            def bday_greetings_menu():
                uh=int(input("Enter no. of birthday greetings you wanna generate:-"))
                for i in range ( 0 , uh):
                    try:
                        name=input("Enter name of dog :-")
                        age=input("Enter how many years he got old:-")
                    except ValueError:
                        print("INVALID INPUT ENTERED")
                    except TypeError:
                        print("INPUT TYPE MISMATCHED")
                    else:
                        q="select * from birthday_greetings"
                        cur.execute(q)
                        data=cur.fetchall()
                        grtngs=data 
                        selected_greetings= random.choice(grtngs)
                        for i in selected_greetings:
                            print(i .format(name=name,age=age) )
            bday_greetings_menu() # f denotes f- strings
        elif cc == 6:
            print("WELCOME TO THE HEALTH TIPS CORNERS- BECAUSE YOUTR PET DESERVES THE BEST CARE")
            print("LET'S KEEP THOSE TAILS WAGGING AND PAWS HEALTHY !!!! ACCESSING HEALTH TIPS")
            print("HERE'S WHERE WELLNESS BEGINS --->> FETCHING EXPERT TIPS FOR YOUR FURRY FRIENDS")
            print("PLEASE DONT RELY ON THESE TIPS ALONE , VISIT VETERINARY DOCTOR IN CASE OF EMERGENCIES AND DETEORATING HEALTH OF YOUR PUP")
            try:
                uh=int(input("Enter number of dogs for which you need advice:-"))
                for i in range (0 , uh):
                    print(" SELECT THE BREED OF YOUR DOGS OUT OF AVAILABLE BREEDS:-")
                    print("1 for LABRADOR RETRIVIER , GOLDEN RETRIEVER , DOODLE")
                    print("2 for SHIN TZU , POMERIAN ,LHASA APSO")
                    print("3 for GERMAN SHEPHERD , ROUGH COOLIE , DOBERMAN")
                    print("4 for INDIES")
                    print("5 for OTHERS")
                    brd=int(input("Enter keyword to specify  breed of your dog:-"))
                    age= int(input("Enter age of your dog:-"))
                    if brd==1:
                        print(" AMAZING YOUR DOG IS A LOVABLE LUMP")
                        if age >0 and age<=1:
                            q="select advice from health_advice where (breed= 'labrador'and age='0-1') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >1 and age<=7:
                            q="select advice from health_advice where (breed= 'labrador'and age='+1-7') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >7 and age<13:
                            q="select advice from health_advice where (breed= 'labrador'and age='+7-13') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                    elif brd == 2:
                        print("SMART , CUTE AND FOREVER LOYAL")
                        if age>0 and age<=1:
                            q="select advice from health_advice where (breed= 'shin tzu'and age='0-1') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >1 and age<=7:
                            q="select advice from health_advice where (breed= 'shin tzu'and age='+1-7') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >7 and age<13:
                            q="select advice from health_advice where (breed= 'shin tzu'and age='+7-13') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                    elif brd == 3:
                        print("A NOBLE HEART IN A FEARLESS FRAME")
                        if age >0 and age<=1:
                            q="select advice from health_advice where (breed= 'GSD'and age='0-1') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >1 and age<=7:
                            q="select advice from health_advice where (breed= 'GSD'and age='+1-7') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >7 and age<13:
                            q="select advice from health_advice where (breed= 'GSD'and age='+7-13') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                    elif brd ==4:
                        print("FREE SPIRIT , GENTLE SOUL , INDIA'S OWN")
                        if age>0 and age<=1:
                            q="select advice from health_advice where (breed= 'indie'and age='0-1') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >1 and age<=7:
                            q="select advice from health_advice where (breed= 'indie'and age='+1-7') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >7 and age<13:
                            q="select advice from health_advice where (breed= 'indie'and age='+7-13') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                    elif brd == 5:
                        print("A wagging tail , a heart that never fails")
                        if age>0 and age<=1:
                            q="select advice from health_advice where (breed= 'others'and age='0-1') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >1 and age<=7:
                            q="select advice from health_advice where (breed= 'others'and age='+1-7') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        elif age >7 and age<13:
                            q="select advice from health_advice where (breed= 'others'and age='+7-13') "
                            cur.execute(q)
                            data=cur.fetchall()
                            for i in data:
                                print(i[0])
                        else:
                            print("INVALID INFORMATION ADDED")
                    else:
                        print("INVALID INPUT ENTERED")
            except ValueError:
                print("INVALID INPUT ENTERED")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
        elif cc== 7:
            print("<<<<<<<<<<<<<<<<<<<<<<<<WELCOME TO THE DONATION DEN >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("<<<<<<<<<<<<<YOUR KINDNESSS CAN LIGHT UP TAILS WITH JOY AND BELLIES WITH LOVE>>>>>>>>>>>>>>>>>>")
            print("At TINY TAILS CAFE , our mission beyond tasty treats and cozy corners -------> we are here to create a better life for our fur babies")
            print("MAJOR OBJECTIVES OF PAWS FOR A PURPOSE")
            print("1]Support medical care of rescued animals")
            print("2] Provide nutritious meals to rescued animals")
            print("3]Donations act as aid in adoption efforts")
            print("4] Promote awareness of responsible pet care")
            try:
                donator=input("Enter your name:-")
                amt=input("Enter donating amount ( in dollars):-")
                q="insert into donors_details values ('{}',{})" .format(donator , amt)
                cur.execute(q)
                mydb.commit()
            except ValueError:
                print("INVALID INPUT ENTERED")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            else:
                print("Thank you for the paw - some contribution .\n Because of your kindness , a furry friend is smiling brighter today .\n Your support help us care , heal and bring hope to tails in need. \nYOU'RE A TRUE HERO")
        elif cc == 8:
            print("<<<<<<<<<<<<<<<<<EVERY INPUT COUNTS>>>>>>>>>>>>>>>>>>>")
            print("WELCOME TO REVIEW AND SUGGESTION CORNER")
            print("WE'D LOVE TO HEAR YOUR THOUGHTS, WAGGING PRAISES , OR PAW-SITIVE IDEAS")
            try:
                nm=input("Enter name:")
                fs=input("Please input your review or suggestion:-")
                q="insert into reviews_suggestions values ('{}' , '{}') " .format(nm,fs)
                cur.execute(q)
                mydb.commit()
            except ValueError:
                print("INVALID INPUT ENTERED")
            except TypeError:
                print("INPUT TYPE MISMATCHED")
            else:
                print("THANK YOU FOR YOUR VALUEABLE FEEDBACK.")
                print("YOUR THOUGHTS HELP US GROW AND MAKE TINY TAILS CAFE A BETTER PLACE FOR BOTH PETS AND THEIR PEOPLE")
        elif cc == 9:
            print("-----------------------------------------------------------------------------------------------------------------------------------------------------")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<THANKS FOR VISITING>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<TINY>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<TAILS>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<CAFE>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
            print("{{{{{{{{{{{{{{{ WE HOPE YOU AND YOUR FURRY FRIEND HAD A PAW - SITIVE EXPERIENCE }}}}}}}}}}}}}}}}}}}}}}")
            print("{{{{{{{{{{{{{{{COME BACK SOON FOR MORE TAIL - WAGGING MOMENTS!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!}}}}}}}}}}}}}}}}}}}}}}}")
            print("----------------------------------------------------------------------------------------------------------------------------------------------------------")
            exit()
elif choice == '3':
    print("______________________________________________________________________________________________________________________")
    print("<><><><><><><><><>THANK YOU FOR BEING A PART OF TINY TAILS CAFE JOURNEY<><><><><><><><><><><><><>")
    print("<><><><><><>WISHING YOU AND YOUR FURRY COMPANION LOTS OF LOVE , LICKS AND LAUGHTER<><><><><><>")
    print("<><><><><><><><>SEE YOU AGAIN SOON !!!!!!!!!!!!!!!!!!!! ----> UNTIL THEN , STAY PAW - SOME<><><><><><><><><><><>")
    exit()

              
        
            
                        
                            
