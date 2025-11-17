from datetime import datetime as dt
from datetime import timedelta as dt1
import re
from tabulate import tabulate
from colorama import Fore, Style
import tkinter as tk
from tkinter import messagebox
import mysql.connector
import random

conn = mysql.connector.connect(
        host="localhost",
        user="Maddy",
        password="Madhvan$even49",
        database="bank_management"
    )
cursor = conn.cursor()


class User:


    def __init__(self):
        self.user={}
        self.nbr=[]
        self.load_data()


    def load_data(self):
        s="SELECT username, password , phone from customers"
        cursor.execute(s)
        res = cursor.fetchall()
        for i in res:
            self.user[i[0]] = i[1]
            self.nbr.append(i[2])

    def checknbr(self,nbr1):

        if nbr1 in self.nbr:
            return True
        else:
            return False

    def validatenbr(self):
        # phone = ""
        while True:
            phone = input("Enter Your Mobile Number: ").strip()
            c = bool(re.match(r"^\d{10}$",phone))
            if c:
                break
            else:
                print("Please Enter 10 Digit Mobile Number")
                continue
        return phone



    def validatedob(self):
        dob = ""
        while True:
            try:
                dob = input("Enter Your Date of Birth(DD-MM-YYYY): ").strip()
                date = dt.strptime(dob,"%d-%m-%Y")
            except ValueError :
                print("Please Enter a Valid Date")
                continue
            if date >= dt.now():
                print("Please Enter a Valid Date")
            else:
                break
        return dob

    def validateemail(self):
        # email = ""
        while True:
            email = input("Enter Your Email Address: ").strip()
            c = bool(re.match(r"^[\w.-]+@[a-zA-Z]+\.[a-zA-Z]{2,}$", email))
            if c:
                break
            else:
                print("Please Enter Valid Email Address")
                continue
        return email

    def generateuname(self,name,dob):
        year = dob.split("-")
        # n = ""
        if len(name)<4:
            n=name[0::]
        else:
            n=name[0:4]
        username = n+year[2]
        # print(username)
        return username

    def validate_password(self,password):
        # Minimum length of the password
        if len(password) < 8:
            return False, "Password must be at least 8 characters long."

        # Check for at least one uppercase letter
        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter."

        # Check for at least one lowercase letter
        if not re.search(r'[a-z]', password):
            return False, "Password must contain at least one lowercase letter."

        # Check for at least one digit
        if not re.search(r'[0-9]', password):
            return False, "Password must contain at least one digit."

        # Check for at least one special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False, "Password must contain at least one special character."

        # If all checks pass
        return True, "Password is valid."

    def get_valid_password(self):
        while True:
            password = input("Enter a password: ")
            is_valid, message = self.validate_password(password)
            if is_valid:
                print(message)
                return password
            else:
                print(f"Invalid password: {message}. Please try again.")


    def register(self):
        try:
            name = input("Enter Your Name: ").strip()
            phone = self.validatenbr()
            c2 = self.checknbr(phone)
            if c2:
                print("Number Already Registered\nPlease Register with another Number\n\n")
                return
            email = self.validateemail()
            dob = self.validatedob()
            address = input("Enter Your Address: ").strip()
            username = self.generateuname(name,dob)
            password = self.get_valid_password()
            s1 = "INSERT INTO customers (name,address,phone,email,dob,username,password) VALUES(%s , %s , %s , %s , %s , %s , %s)"
            b1 = (name,address,phone,email,dob,username,password)
            cursor.execute(s1,b1)
            conn.commit()
            s2 = "SELECT customer_id from customers WHERE username = %s"
            b2 = (username,)
            cursor.execute(s2,b2)
            cid = cursor.fetchall()
            # print(cid)

            while True:
                print("Select Your Account Type: ")
                print("a. Savings")
                print("b. Current\n")
                ch = input("Enter Your Choice: ").lower()
                if ch == 'a':
                    acctype = "Savings"
                    break
                elif ch == 'b':
                    acctype = "Current"
                    break
                else:
                    print("Please Enter Valid Account Type...\n")


            B = Bank()
            bal = B.get_initial_bal()
            s3 = "INSERT INTO accounts (customer_id , account_type,balance) VALUES (%s,%s,%s)"
            b3 = (cid[0][0],acctype,bal)
            cursor.execute(s3,b3)
            conn.commit()
            print("Your Username is",username)
            print("\n\n")

        except Exception as e1:
            # print(e1)
            print("PLease Try Again")

    def login(self,username,password):
        # print(self.user)
        if username in self.user:
            if self.user[username] == password:
                return True
            else:
                print("Please Enter Valid Credentials\n")
                return False
        else:
            print("No Such User Exists\n")


    def getnotifications(self,custid):
        q = "SELECT * FROM notifications WHERE customer_id = %s AND read1 = %s"
        cursor.execute(q,(custid,0))
        res = cursor.fetchall()
        return res


    def printnotifications(self,res,custid):
        print("\n")
        if not res:
            print("No New Notifications\n\n")
            return

        for i in res:
            nid , cid , message , datetime , read1 = i
            # print(f"Date & Time: {datetime}")
            print(f"Message: {message}\n")

        print("\n\n")
        q1 = "UPDATE notifications SET read1 = %s WHERE customer_id = %s"
        cursor.execute(q1, (1, custid))
        conn.commit()




class Bank:
    def get_initial_bal(self):
        try:
            while True:
                bal = int(input("Enter Initial Balance (must be greater than 5000)"))
                if bal>5000:
                    return bal
                else:

                    continue
        except Exception:
            print("Please Try Again\n\n")
            self.get_initial_bal()

    def checkbal(self,accid):
        s5 = """
        SELECT c.name, a.account_type, a.balance
        FROM accounts a
        JOIN customers c ON a.customer_id = c.customer_id
        WHERE a.account_id = %s
        """
        b5 = (accid,)
        cursor.execute(s5,b5)
        res5 = cursor.fetchone()
        if res5:
            table = [[res5[0], res5[1], f"\u20B9{res5[2]:,.2f}"]]
            headers = ["Customer Name", "Account Type", "Available Balance"]
            print("\n" + tabulate(table, headers, tablefmt="fancy_grid"),"\n")
        else:
            print("\n⚠️  Account not found.")

    def deposit(self,accid,custid):
        s6 = "SELECT balance FROM accounts WHERE account_id = %s "
        b6 = (accid,)
        cursor.execute(s6,b6)
        res6 = cursor.fetchone()
        # print(res6[0])
        try:
            depositamt = int(input("Enter the Amount You Want to Deposit: "))
            if depositamt<=0:
                print("Please Enter Valid Input\n\n")
                # self.deposit(accid)
                return
            finalbal = res6[0] + depositamt
            # print(finalbal)
            s7 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
            b7=(finalbal,accid)
            cursor.execute(s7,b7)
            conn.commit()
            print("Money Deposited Successfully\n\n")
            s9 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
            b9 = (accid,"Deposit",depositamt,finalbal)
            cursor.execute(s9,b9)
            conn.commit()


            msg = "You Deposited \u20B9"+str(depositamt)+" on "+str(dt.now())
            ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
            ntl = (custid,msg)
            cursor.execute(ntq,ntl)
            conn.commit()

        except Exception as e:
            # print(e,"inside deposit method")
            print("Please Enter Valid Input\n\n")
            self.deposit(accid,custid)

    def withdraw(self,accid,custid):
        s10 = "SELECT balance FROM accounts WHERE account_id = %s "
        b10 = (accid,)
        cursor.execute(s10, b10)
        res10 = cursor.fetchone()
        try:
            withdrawamt = int(input("Enter Money You Want to Withdraw: "))
            if withdrawamt<=0:
                print("Please Enter Valid Input\n\n")
                return
            if withdrawamt>res10[0]:
                print("Cannot Withdraw",withdrawamt,'from',res10[0],"\n\n")
                return
            else:
                finalbal = res10[0] - withdrawamt
                s11 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
                b11 = (finalbal, accid)
                cursor.execute(s11, b11)
                conn.commit()

                print("Withdraw Successfull\n\n")
                s12 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
                b12 = (accid, "Withdrawal", withdrawamt, finalbal)
                cursor.execute(s12, b12)
                conn.commit()

                msg = "You Withdrawed \u20B9" + str(withdrawamt) + " on " + str(dt.now())
                ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
                ntl = (custid, msg)
                cursor.execute(ntq, ntl)
                conn.commit()

        except Exception as e:
            # print(e,"inside withdraw method")
            print("Please Enter Valid Input\n\n")
            self.withdraw(accid,custid)

    def transactionhistory(self,accid):
        # transaction history fetch krse
        s13 = "SELECT * FROM transactions WHERE account_id = %s"
        b13 = (accid,)
        cursor.execute(s13,b13)
        res13 = cursor.fetchall()

        # column names get karavse (cursor.description == metadata of table(column names))
        column_names = [i[0] for i in cursor.description]

        table_data = [] # Console ma print karava mate
        raw_table_data = [] # File ma write karava mate

        # Individual Values fetch karave che
        if res13:
            first_transaction = res13[0]
            transaction_type = first_transaction[2]
            amount = first_transaction[3]
            updated_balance = first_transaction[4]

            # Initial Balance ni condition
            if transaction_type.lower() == "deposit":
                initial_balance = updated_balance - amount
            elif transaction_type.lower() == "withdrawal":
                initial_balance = updated_balance + amount
            else:
                initial_balance = updated_balance

            # first line append karave che to print
            table_data.append(["--", "--", "Initial Balance", "--", initial_balance, "--"])
            raw_table_data.append(["--", "--", "Initial Balance", "--", initial_balance, "--"])

            for i in res13:
                transaction_type = i[2]
                amount = i[3]
                # color aape che withdrawal ne red , deposit ne green
                if transaction_type.lower() == "deposit":
                    color = Fore.GREEN
                    sign = "+"
                else:
                    color = Fore.RED
                    sign = "-"

                colored_row = list(i)
                colored_row[2] = color + transaction_type + Style.RESET_ALL
                #Style.RESER_ALL etle lakhyu because colorama module ni property che ke
                # if FORE.colour vaparyu to ena pachini badhi line mate thai jse.
                # So by using this ena pachini next line default color  ma aai jse
                colored_row[3] = color + f"{sign}{amount}" + Style.RESET_ALL

                # Respective list ma append karave che
                table_data.append(colored_row)
                raw_table_data.append(list(i[:2]) + [transaction_type, f"{sign}{amount}"] + list(i[4:]))

            # terminal ma print karava mate
            print(tabulate(table_data, headers=column_names, tablefmt="fancy_grid"))

            # file ma write karava mate
            txt_filename = "transaction_history.txt"
            with open(txt_filename, "w", encoding="utf-8") as txt_file:
                txt_file.write(tabulate(raw_table_data, headers=column_names, tablefmt="fancy_grid"))
            print(Fore.CYAN + f"✅ Table saved as {txt_filename}" + Style.RESET_ALL)

    def transfermoney(self,senderaccid,sendercustid):
        try:
            receiverphonenbr = int(input("Enter Receiver Phone Number: "))
            receiveraccid = int(input("Enter Reciever Account Number: "))
            if receiveraccid == senderaccid:
                print("You Cannot Transfer Money To Yourself\n\n")
                return

            q = "SELECT customer_id FROM customers WHERE phone = %s "
            cursor.execute(q,(receiverphonenbr,))
            res = cursor.fetchone()
            if not res:
                print("No Such User Found\n\n")
                return
            receivercustid = res[0]
            # print(receivercustid)

            q1 = "SELECT account_id FROM accounts WHERE customer_id = %s"
            cursor.execute(q1,(receivercustid,))
            res1 = cursor.fetchone()
            if not res1:
                print("No Such User Found\n\n")
                return
            receiveraccid1 = res1[0]
            # print(receiveraccid1)

            if receiveraccid == receiveraccid1:
                q2 = "SELECT name FROM customers WHERE customer_id = %s"
                cursor.execute(q2,(receivercustid,))
                res2 = cursor.fetchone()
                print("\nPlease Verify Details of the Receiver")
                print("Name: ",res2[0])
                print("Account Number: ",receiveraccid1)
                print("Contact Number: ",receiverphonenbr,"\n")

                print("1. Continue to Transfer Money")
                print("2. Edit Details")
                print("0. Go Back")

                ch = int(input("Please Enter Your Choice: "))
                match ch:
                    case 1:
                        # Withdraw from Sender Starts
                        s10 = "SELECT balance FROM accounts WHERE account_id = %s "
                        b10 = (senderaccid,)
                        cursor.execute(s10, b10)
                        res10 = cursor.fetchone()
                        try:
                            withdrawamt = int(input("Enter Money You Want to Tramsfer: "))
                            if withdrawamt <= 0:
                                print("Please Enter Valid Input\n\n")
                                return
                            if withdrawamt > res10[0]:
                                print("Cannot Transfer", withdrawamt, 'from', res10[0], "\n\n")
                                return
                            else:
                                finalbal = res10[0] - withdrawamt
                                s11 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
                                b11 = (finalbal, senderaccid)
                                cursor.execute(s11, b11)
                                conn.commit()

                                print("Withdraw Successfull\n\n")
                                s12 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
                                ttype1 = "Sent \u20B9"+str(withdrawamt)+" to Account Number"+str(receiveraccid1)
                                b12 = (senderaccid, ttype1, withdrawamt, finalbal)
                                cursor.execute(s12, b12)
                                conn.commit()

                                msg = "You Transfered \u20B9" + str(withdrawamt) + " on " + str(dt.now())+" to Account Number"+ str(senderaccid)
                                ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
                                ntl = (sendercustid, msg)
                                cursor.execute(ntq, ntl)
                                conn.commit()
                            # Withdraw from Sender ENDS


                            # Deposit to Receiver STARTS
                            s6 = "SELECT balance FROM accounts WHERE account_id = %s "
                            b6 = (receiveraccid1,)
                            cursor.execute(s6, b6)
                            res6 = cursor.fetchone()
                            depositamt = withdrawamt
                            if depositamt <=0:
                                print("Please Enter Valid Input\n\n")
                                # self.deposit(accid)
                                return
                            finalbal = res6[0] + depositamt
                            # print(finalbal)
                            s7 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
                            b7 = (finalbal, receiveraccid1)
                            cursor.execute(s7, b7)
                            conn.commit()
                            print("Money Deposited Successfully\n\n")
                            s9 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
                            ttype = "Received \u20B9"+ str(depositamt)+" from Account Number"+str(senderaccid)
                            b9 = (receiveraccid1, ttype, depositamt, finalbal)
                            cursor.execute(s9, b9)
                            conn.commit()

                            msg = "You Received \u20B9" + str(depositamt) + " on " + str(dt.now())+" from Account Number"+str(senderaccid)
                            ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
                            ntl = (receivercustid, msg)
                            cursor.execute(ntq, ntl)
                            conn.commit()




                        except Exception as e:
                            # print(e, "inside transfermoney method")
                            print("Please Enter Valid Input\n\n")
                            self.transfermoney(senderaccid, sendercustid)
                    case 2:
                        self.transfermoney(senderaccid,sendercustid)
                    case 0:
                        print("\n\n")
                        return
                    case _:
                        print("Please Try Again")

            else:
                print("No Such User Found\n\n")
                return




        except Exception as e:
            # print(e,"inside transfermoney method\n\n")
            print("Something went wrong\nPlease Try Again")
            self.transfermoney(senderaccid,sendercustid)


    def accountoperations(self,custid,user):
        try:
            s8 = "SELECT account_id FROM accounts WHERE customer_id = %s"
            b8 = (custid,)
            cursor.execute(s8,b8)
            res8 = cursor.fetchone()
            # print(res8)
            accountid = res8[0]
            # print(accountid)
            while True:
                notifications = user.getnotifications(custid)
                if len(notifications)>0:
                    print("You have",len(notifications),"new Notifications")
                print("1. Check Balance")
                print("2. Deposit")
                print("3. Withdraw")
                print("4. Transfer Money")
                print("5. Check Transaction History")
                print("6. View Notifications")
                print("0. Go Back")
                ch123 = int(input("Enter Your Choice: "))
                match ch123:
                    case 1:
                        self.checkbal(accountid)
                    case 2:
                        self.deposit(accountid,custid)
                    case 3:
                        self.withdraw(accountid,custid)
                    case 4:
                        self.transfermoney(accountid,custid)
                    case 5:
                        self.transactionhistory(accountid)
                    case 6:
                        user.printnotifications(notifications,custid)
                    case 0:
                        print("\n\n")
                        break
                    case _:
                        print("Please Enter Valid Choice")
        except Exception as e:
            # print(e,"inside accountoperations method")
            print("Please Try Again")
            self.accountoperations(custid,user)

class Loan(Bank):
    def add_loan(self,custid,loan_type,loan_amount,interest_rate,tenure,repay_amount,loan_status='Active'):
        q = "INSERT INTO loans (customer_id,loan_amount,interest_rate,tenure,loan_type,loan_status,repay_amount) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        b = (custid,loan_amount,interest_rate,tenure,loan_type,loan_status,repay_amount)
        cursor.execute(q,b)
        conn.commit()
        print(f"Loan Success For CustomerID: {custid}")

        q2 = 'SELECT account_id FROM accounts WHERE customer_id = %s'
        cursor.execute(q2, (custid,))
        res2 = cursor.fetchone()
        accid = res2[0]


        s6 = "SELECT balance FROM accounts WHERE account_id = %s "
        b6 = (accid,)
        cursor.execute(s6, b6)
        res6 = cursor.fetchone()

        depositamt = loan_amount
        if depositamt < 0:
            print("Please Enter Valid Input\n\n")
            # self.deposit(accid)
            return
        finalbal = res6[0] + depositamt
        # print(finalbal)
        s7 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
        b7 = (finalbal, accid)
        cursor.execute(s7, b7)
        conn.commit()
        print("Money Credited Successfully\n\n")
        s9 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
        b9 = (accid, "Loan Credit", depositamt, finalbal)
        cursor.execute(s9, b9)
        conn.commit()

        msg = "You Recieved Loan Money of \u20B9" + str(depositamt) + " on " + str(dt.now())
        ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
        ntl = (custid, msg)
        cursor.execute(ntq, ntl)
        conn.commit()




    def calc_emi(self,principal,annual_rate,tenure_months):
        monthly_rate = annual_rate/(12*100)
        emi = (principal * monthly_rate * pow(1 + monthly_rate, tenure_months)) / (
                    pow(1 + monthly_rate, tenure_months) - 1)
        total_payment = emi * tenure_months
        total_interest = total_payment - principal
        total_payment1 = int(total_payment)
        return emi, total_payment1, total_interest

    def loan_apply(self,custid):
        file_name = "loan_statement_of"+str(custid)+".txt"
        while True:
            try:
                print("\n\n")
                print("WELCOME TO LOAN APPLICATION\n")
                # print("=============================")
                print("1. Apply For New Loan")
                print("2. View Active Loans")
                print("3. View Loan History")
                print("0. Go Back \n")
                ch = int(input("Please Enter Your Choice: "))
                match ch:
                    case 1:
                        print("\n")

                        loan_check_query = 'SELECT COUNT(*) FROM loans WHERE customer_id = %s AND loan_status = %s'
                        cursor.execute(loan_check_query,(custid,'Active'))
                        result = cursor.fetchone()[0]
                        if result>0:
                            print("You Already have an Active Loan\nCannot Apply for New Loan\n\n")
                            return

                        loan_types = {
                            "1": ("Home Loan", 7.5),
                            "2": ("Personal Loan", 11.0),
                            "3": ("Auto Loan", 9.0),
                            "4": ("Education Loan", 5.5),
                            "5": ("Business Loan", 10.0),
                            "6": ("Gold Loan", 8.5)
                        }
                        print("\nSelect Loan Type:")
                        for key, (loan_name, rate) in loan_types.items():
                            print(f"{key}. {loan_name} (Interest Rate: {rate}%)")

                        loan_choice = input("Enter your choice (1-6): ")
                        loan_type, interest_rate = loan_types.get(loan_choice, (None, None))
                        if not loan_type:
                            print("Invalid loan type selected. Exiting.")
                            continue
                        loan_amount = int(input(f"\nEnter the loan amount for {loan_type}: ₹"))
                        print("\nSelect Tenure (in months):")
                        tenures = [12, 24, 36, 48, 60, 72]
                        for idx, months in enumerate(tenures, 1):
                            print(f"{idx}. {months} months")

                        tenure_choice = int(input("Enter your choice (1-6): "))
                        tenure_months = tenures[tenure_choice - 1]
                        emi, total_payment, total_interest = self.calc_emi(loan_amount, interest_rate, tenure_months)
                        print(f"\n{Fore.BLUE}{Style.BRIGHT}--- Loan Details ---{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Loan Type:{Style.RESET_ALL} {Fore.CYAN}{loan_type}{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Loan Amount:{Style.RESET_ALL} {Fore.GREEN}₹{loan_amount:,.2f}{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Interest Rate:{Style.RESET_ALL} {Fore.YELLOW}{interest_rate}%{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Tenure:{Style.RESET_ALL} {Fore.YELLOW}{tenure_months} months{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Monthly EMI:{Style.RESET_ALL} {Fore.MAGENTA}₹{emi:,.2f}{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Total Payment (Principal + Interest):{Style.RESET_ALL} {Fore.GREEN}₹{total_payment:,.2f}{Style.RESET_ALL}")
                        print(f"{Fore.WHITE}{Style.BRIGHT}Total Interest Payable:{Style.RESET_ALL} {Fore.RED}{Style.BRIGHT}₹{total_interest:,.2f}{Style.RESET_ALL}")
                        confirm = input("\nDo you want to confirm this loan? (yes/no): ").strip().lower()

                        if confirm == 'yes':
                            self.add_loan(custid, loan_type, loan_amount, interest_rate, tenure_months,total_payment)
                            file_name = self.generate_loan_statement(total_payment, interest_rate, tenure_months, custid, 'no')


                            # Initialize root window inside the condition
                            root = tk.Tk()
                            root.withdraw()  # Hide the root window

                            root.attributes('-topmost', True)  # Keep on top
                            root.focus_force()

                            open_statement = messagebox.askyesno(
                                "Open Loan Statement",
                                "Would you like to view your loan statement now?",
                                parent=root
                            )

                            if open_statement:
                                file_name = self.generate_loan_statement(total_payment,interest_rate,tenure_months,custid,'yes')
                                # Print 'Hello' in the console
                            else:
                                messagebox.showinfo("Thank You", "Thank you for using our service!", parent=root)

                            root.destroy()  # Properly close the root window after dialogs
                        else:
                            print("Loan application canceled. You can start again if needed.")
                    case 2:
                        self.pay_emi(custid)
                    case 3:
                        self.loan_history(custid)
                    case 0:
                        break
                    case _:
                        print("Please Enter Valid Input")
            except Exception as e:
                # print(e,"inside loan_apply method")
                print("Please Try Again")

    def generate_loan_statement(self,loan_amount, annual_interest_rate, tenure_months,custid,print1, start_date=None):
        # Initialize the start date
        if not start_date:
            start_date = dt.today()

        # Calculate monthly interest rate
        monthly_interest_rate = annual_interest_rate / (12 * 100)

        # Calculate EMI using the formula
        emi = loan_amount * monthly_interest_rate * (pow(1 + monthly_interest_rate, tenure_months)) / \
              (pow(1 + monthly_interest_rate, tenure_months) - 1)

        remaining_balance = loan_amount
        statement = []

        # Loop through each month to generate the statement
        for i in range(1, tenure_months + 1):
            # Calculate interest and principal for this month
            interest_payment = remaining_balance * monthly_interest_rate
            principal_payment = emi - interest_payment
            remaining_balance -= principal_payment

            # Ensure the remaining balance doesn't go negative due to floating point precision
            if remaining_balance < 0:
                remaining_balance = 0

            # Calculate due date
            due_date = start_date + dt1(days=31 * i)

            # Add the record to the statement
            statement.append([
                i,
                due_date.strftime('%Y-%m-%d'),
                f"₹{principal_payment:,.2f}",
                f"₹{interest_payment:,.2f}",
                f"₹{remaining_balance:,.2f}"
            ])

        # Display the statement using tabulate
        if print1=='yes':
            print("\n--- Loan Statement ---\n")
            print(tabulate(statement, headers=["Serial No.", "EMI Due Date", "Principal", "Interest", "Remaining Balance"], tablefmt="fancy_grid"))

        file_name = "loan_statement_of"+str(custid)+".txt"

        with open(file_name,'w',encoding='utf-8') as file:
            file.write("--------------------Loan Statement--------------------\n\n")
            file.write(tabulate(statement,headers=["Serial No.", "EMI Due Date", "Principal", "Interest", "Remaining Balance"],tablefmt='grid'))
            file.write("\n")
        print(f"Loan Statement saved successfully as {file_name}")

        return file_name

    def pay_emi(self,custid):
        q = "SELECT loan_id,loan_amount,interest_rate,tenure,loan_type,repay_amount FROM loans WHERE customer_id = %s AND loan_status=%s"
        cursor.execute(q,(custid,'Active'))
        res = cursor.fetchone()
        if not res:
            print("You do not have any active Loans")
            return
        loan_id = res[0]
        loan_amount = res[1]
        repay_amount = res[-1]
        # print("Loan_id -->",loan_id)
        # print("Loan Amount --> ",loan_amount)
        remaining_amount = repay_amount

        q1 = "SELECT SUM(amount_paid) FROM loan_repayments WHERE loan_id = %s"
        cursor.execute(q1,(loan_id,))
        res1 = cursor.fetchone()
        # print(res1)
        if res1[0] is None:
            remaining_amount = repay_amount
        else:
            paid_amount = res1[0]
            remaining_amount = int(repay_amount-paid_amount)
        # print(remaining_amount)
        loan_details = list(res)
        loan_details[-1] = str(remaining_amount)
        # print(loan_details)
        print(tabulate([loan_details],headers=['Loan_ID','Loan_amount','Interest_Rate','Tenure(in months)','Loan_Type','Remaining Amount'],tablefmt='pretty'))

        pay = input("Do you want to Pay EMI? (y/n) ").strip().lower()
        if pay!='y':
            return


        q2 = 'SELECT account_id FROM accounts WHERE customer_id = %s'
        cursor.execute(q2,(custid,))
        res2 = cursor.fetchone()
        accid = res2[0]

        s10 = "SELECT balance FROM accounts WHERE account_id = %s "
        b10 = (accid,)
        cursor.execute(s10, b10)
        res10 = cursor.fetchone()

        while True:
            try:
                repay_amt = int(input("Please Enter Installment Amount: "))
                if repay_amt>0 and repay_amt<=remaining_amount:

                    withdrawamt = repay_amt
                    if withdrawamt > res10[0]:
                        print("Cannot Withdraw", withdrawamt, 'from', res10[0], "\n\n")
                        return
                    else:
                        finalbal = res10[0] - withdrawamt
                        s11 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
                        b11 = (finalbal, accid)
                        cursor.execute(s11, b11)
                        conn.commit()

                        print("Loan Installment Paid Successfully\n\n")
                        s12 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
                        b12 = (accid, "Loan_EMI", withdrawamt, finalbal)
                        cursor.execute(s12, b12)
                        conn.commit()

                        msg = "You Paid Loan_Installment of \u20B9" + str(withdrawamt) + " on " + str(dt.now())
                        ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
                        ntl = (custid, msg)
                        cursor.execute(ntq, ntl)
                        conn.commit()

                        remaining_amount = remaining_amount-repay_amt
                        q3 = "INSERT INTO loan_repayments (loan_id,amount_paid,remaining_balance) VALUES (%s,%s,%s)"
                        cursor.execute(q3,(loan_id,repay_amt,remaining_amount))
                        conn.commit()


                        if remaining_amount == 0:
                            loan_status_update_query = 'UPDATE loans SET loan_status = %s WHERE loan_id = %s'
                            cursor.execute(loan_status_update_query,('Closed',loan_id))
                            conn.commit()


                        return
                else:
                    print("Please Enter Valid Amount")
            except Exception as e:
                print("Please Enter Valid Amount")

    def loan_history(self,custid):
        q = 'SELECT loan_id,loan_amount,interest_rate,tenure,loan_type,loan_status,repay_amount FROM loans WHERE customer_id=%s'
        cursor.execute(q,(custid,))
        res = cursor.fetchall()
        print(tabulate(res,headers=['Loan_ID','Loan_Amount','Interest Rate (in %)','Tenure (in months)','Loan_type','Loan_Status','Remaining Amount'],tablefmt='fancy_grid'))

class Fastag(Bank):
    def fastagmenu(self,custid,accid):
        while True:
            try:
                print("\n\n")
                print("1. Apply For New Fasttag")
                print("2. View Fasttag Balance")
                print("3. Recharge Fasttag")
                print("4. Start Fasttag Simulation")
                print("5. View Fasttag History")
                print("0. Exit Fasttag Menu")
                ch = int(input("Please Enter Your Choice: "))
                match ch:
                    case 1:
                        self.apply_for_fastag(accid,custid)
                    case 2:
                        self.check_fastag_bal()
                    case 3:
                        self.add_balance_to_fasttag(accid,custid)
                    case 4:
                        self.fasttag_transactions()
                    case 5:
                        self.view_fasttag_history()
                    case 0:
                        break
                    case _:
                        print("Please Enter Valid Option")
            except Exception as e:
                # print(e,'inside fastagmenu method\n\n')
                print("Please Try Again")


    def apply_for_fastag(self,accid,custid):

        while True:
            vehicle_nbr = input("Enter Your Vehicle Number: ")
            pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{0,2}[0-9]{4}$"
            if re.match(pattern,vehicle_nbr):
                q1 = "SELECT COUNT(fasttag_id) FROM fasttags WHERE vehicle_number = %s"
                cursor.execute(q1,(vehicle_nbr,))
                count1 = cursor.fetchone()[0]
                if(count1==1):
                    print("There is already an fasttag registered for this vehicle Number\n\n")
                    return
                break
            else:
                print("Please Enter Valid Vehicle Number")
                continue
        current_year = dt.now().year
        fasttagid = str(current_year)+'AZ'+str(accid)+str(vehicle_nbr[-4::])

        s10 = "SELECT balance FROM accounts WHERE account_id = %s "
        b10 = (accid,)
        cursor.execute(s10, b10)
        res10 = cursor.fetchone()

        withdrawamt = int(input("Enter Money You Want to Add to Fasttag Wallet: "))
        if withdrawamt <= 0:
            print("Please Enter Valid Input\n\n")
            return
        if withdrawamt > res10[0]:
            print("Cannot Withdraw", withdrawamt, 'from', res10[0], "\n\n")
            return
        else:
            finalbal = res10[0] - withdrawamt
            s11 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
            b11 = (finalbal, accid)
            cursor.execute(s11, b11)
            conn.commit()

            print("Withdraw Successfull\n\n")
            s12 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
            b12 = (accid, "Sent to Fasttag Wallet", withdrawamt, finalbal)
            cursor.execute(s12, b12)
            conn.commit()

            msg = "You Sent \u20B9" + str(withdrawamt) + " to Fasttag Wallet on " + str(dt.now())
            ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
            ntl = (custid, msg)
            cursor.execute(ntq, ntl)
            conn.commit()

            apply_fasttag_query = 'INSERT INTO fasttags (fasttag_id,account_id,vehicle_number,balance) VALUES (%s,%s,%s,%s)'
            cursor.execute(apply_fasttag_query,(fasttagid,accid,vehicle_nbr,withdrawamt))
            conn.commit()

    def check_fastag_bal(self):
        fasttagid = input("Enter Your Fasttagid: ")
        q = 'SELECT balance FROM fasttags WHERE fasttag_id = %s'
        cursor.execute(q, (fasttagid,))
        fasttag_bal = cursor.fetchone()[0]
        print("Current Available Balance --> ", fasttag_bal)


    def add_balance_to_fasttag(self,accid,custid):
        fasttagid = input("Enter Your Fasttagid: ")
        q = 'SELECT balance FROM fasttags WHERE fasttag_id = %s'
        cursor.execute(q,(fasttagid,))
        fasttag_bal = cursor.fetchone()[0]
        print("Current Available Balance --> ",fasttag_bal)

        s10 = "SELECT balance FROM accounts WHERE account_id = %s "
        b10 = (accid,)
        cursor.execute(s10, b10)
        res10 = cursor.fetchone()

        withdrawamt = int(input("Enter Money You Want to Add to Fasttag Wallet: "))
        if withdrawamt <= 0:
            print("Please Enter Valid Input\n\n")
            return
        if withdrawamt > res10[0]:
            print("Cannot Withdraw", withdrawamt, 'from', res10[0], "\n\n")
            return
        else:
            finalbal = res10[0] - withdrawamt
            s11 = "UPDATE accounts SET balance = %s WHERE account_id = %s"
            b11 = (finalbal, accid)
            cursor.execute(s11, b11)
            conn.commit()

            # print("Withdraw Successfull\n\n")
            s12 = "INSERT INTO transactions (account_id,transaction_type,Amount,Balance) VALUES(%s,%s,%s,%s)"
            b12 = (accid, "Sent to Fasttag Wallet", withdrawamt, finalbal)
            cursor.execute(s12, b12)
            conn.commit()

            msg = "You Sent \u20B9" + str(withdrawamt) + " to Fasttag Wallet on " + str(dt.now())
            ntq = "INSERT INTO notifications (customer_id,message) VALUES (%s,%s)"
            ntl = (custid, msg)
            cursor.execute(ntq, ntl)
            conn.commit()

            fasttag_bal = fasttag_bal+withdrawamt
            q2 = 'UPDATE fasttags SET balance = %s WHERE fasttag_id = %s'
            cursor.execute(q2,(fasttag_bal,fasttagid))
            conn.commit()
            print("Fasttag Wallet Recharge Successfull")

    def fasttag_transactions(self):
        toll_plazas = {
            "DND Flyway": 35,
            "Yamuna Expressway": 150,
            "Rajiv Gandhi Sea Link": 85,
            "Kherki Daula Toll": 60,
            "Mumbai-Pune Expressway": 240,
            "Krishnagiri Toll": 75,
            "Ghodbunder Toll": 55,
            "Chengalpattu Toll": 70,
            "Khalapur Toll": 195,
            "Hebbal Flyover Toll": 40
        }

        fasttagid = input("Enter FasttagID to start Simulation: ")
        cursor.execute("SELECT balance FROM fasttags WHERE fasttag_id = %s", (fasttagid,))
        result = cursor.fetchone()
        if result is None:
            print("Fastag ID not found.")
            return

        balance = result[0]
        print(f"Initial Balance: ₹{balance}")

        selected_tolls = random.sample(list(toll_plazas.items()), 4)

        for toll, price in selected_tolls:
            if balance >= price:
                # Deduct balance and log transaction
                cursor.execute(
                    "INSERT INTO fasttag_usage (fasttag_id, toll_location, amount_deducted) VALUES (%s, %s, %s)",
                    (fasttagid, toll, price))
                cursor.execute("UPDATE fasttags SET balance = balance - %s WHERE fasttag_id = %s", (price, fasttagid))
                balance -= price
                print(f"Charged ₹{price} at {toll}. Remaining Balance: ₹{balance}")
            else:
                print(f"Insufficient balance to pay ₹{price} at {toll}. Skipping...")

        conn.commit()
        print("Fastag transactions completed\n\n")

    def view_fasttag_history(self):
        fasttag_id = input("Enter Fasttag_ID: ")
        q = "SELECT usage_id,toll_location,amount_deducted,usage_time FROM fasttag_usage WHERE fasttag_id = %s"
        cursor.execute(q,(fasttag_id,))
        res = cursor.fetchall()
        count = 1
        new_result = []
        for i in res:
            r = list(i)
            r[0] = count
            count+=1
            r1 = tuple(r)
            new_result.append(r1)
        print(tabulate(new_result,headers=['Sr No.','Toll Plaza','Amount Deducted','Time'],tablefmt='pretty'))




class Main_class:

    def welcome(self,user):
        mloopcondition = True
        while mloopcondition:
            b = Bank()
            print("================================================")
            print("Welcome to City Bank")
            print("1. Register")
            print("2. Login")
            print("0. Exit")
            print("================================================")
            userc = int(input("Enter Your Choice: "))
            match userc:
                case 1:
                    user.register()
                case 2:
                    # s4 = "SELECT customer_id from customers WHERE username = %s"
                    # b4 = ('Madh2005',)
                    # cursor.execute(s4,b4)
                    # custid = cursor.fetchall()
                    # print(custid[0][0])
                    # print("\n\nWelcome to Bank Portal")
                    # self.menu(b,custid[0][0],user)

                    print("\n\n")
                    username = input("Please Enter Your Username: ")
                    password = input("Please Enter Your Password: ")
                    loggedin = user.login(username,password)
                    if loggedin:
                        s4 = "SELECT customer_id from customers WHERE username = %s"
                        b4 = (username,)
                        cursor.execute(s4,b4)
                        custid = cursor.fetchall()
                        # print(custid[0][0])
                        print("\n\nWelcome to Bank Portal")
                        self.menu(b,custid[0][0],user)
                case 0:
                    mloopcondition = False
                    break
                case _:
                    print("Please Enter Valid Choice\n\n")

    def menu(self,bank,custid,user):
        try:
            while True:

                print("1. Account Related Services")
                print("2. Loan Related Services")
                print("3. Fasttag Related Services")
                print("0. Logout")
                ch = int(input("Please Enter Your  Choice: "))
                print("\n")
                match ch:
                    case 1:
                        bank.accountoperations(custid,user)
                    case 2:
                        l1 = Loan()
                        l1.loan_apply(custid)
                    case 3:
                        f1 = Fastag()
                        q2 = 'SELECT account_id FROM accounts WHERE customer_id = %s'
                        cursor.execute(q2, (custid,))
                        res2 = cursor.fetchone()
                        accid = res2[0]
                        f1.fastagmenu(custid,accid)

                    case 0:
                        break
                    case _:
                        print("Please Enter Valid Choice")
        except Exception as e:
            # print(e)
            print("Please Try Again\n\n")
            self.menu(bank,custid,user)


# Starting Flow
def run123():
    m = Main_class()
    u = User()
    try:
        m.welcome(u)
    except Exception as e:
        # print(e)
        print("Please Try Again\n\n")
        run123()
run123()