import pickle
import os

class Bank:
    def __init__(self):
        pass

    def create_account(self):

        print("Enter account no: ", end='')
        acc_no = int(input())
        print("Enter account holder name: ", end='')
        holder_nm = input()
        print("Enter type of account [C/S]: ", end='')
        acc_t = input().lower()
        print("Enter initial amount(>=500 for saving and >=1000 for current): ", end='')
        initial_deposit = int(input())

        fo = open('accounts.txt','rb')
        accounts, holders, acc_type, amt = [], [], [], []

        if os.path.getsize('accounts.txt')>0: #fo.readlines()
           lines =  pickle.load(fo)
        else:
            lines = []

        for i in range(len(lines)):
            line = lines[i][:-1]
            a,h,t,s = line.split()

            if acc_no==a and acc_type==t:
                print(f"\Sorry, Account No: {a} of type {t} already exists!\n")
                fo.close()
                return
            accounts.append(a)
            holders.append(h)
            acc_type.append(t)
            amt.append(s)
        
        if acc_type=='s':
            assert (initial_deposit > 500), "initial deposit amount in savings account must be atleast 500!"
        elif acc_type=='c':
            assert (initial_deposit > 1000), "initial deposit amount in current account must be atleast 1000!"

        fo.close()

        fo = open('accounts.txt','wb')
        l = []
        for i in range(len(lines)):
          l.append(f'{accounts[i]} {holders[i]} {acc_type[i]} {amt[i]}\n')
        l.append(f'{acc_no} {holder_nm} {acc_t} {initial_deposit}\n')
        # fo.write(f'{acc_no} {holder_nm} {acc_type} {initial_deposit}\n')
        pickle.dump(l,fo)
        print("\nYour account has been successfully created!\n")
        fo.close()

    def deposit(self):

        print("Enter account no: ", end='')
        acc_no = input()
        print("Enter amount to deposit: ", end='')
        deposit = int(input())
        
        fo = open('accounts.txt','rb')
        lines = pickle.load(fo) #fo.readlines()
        accounts, holders, acc_type, amt = [], [], [], []
        
        for i in range(len(lines)):
            line = lines[i][:-1]
            a,h,t,s = line.split()
            accounts.append(a)
            holders.append(h)
            acc_type.append(t)
            if acc_no==a:
                amt.append(int(s)+deposit)
                print(f"\nAmount of {deposit} deposited successfully to Account No: {acc_no}\n")
            else:
                amt.append(int(s))

        fo.close()

        fo = open('accounts.txt','wb')
        l = []
        for i in range(len(accounts)):
            l.append(f'{accounts[i]} {holders[i]} {acc_type[i]} {amt[i]}\n')

        pickle.dump(l, fo)
        fo.close()

    def withdraw(self):

        print("Enter account no: ", end='')
        acc_no = input()
        print("Enter amount to withdraw: ", end='')
        withdraw = int(input())
        
        fo = open('accounts.txt','rb+')
        lines = pickle.load(fo) #fo.readlines()
        accounts, holders, acc_type, amt = [], [], [], []
        
        for i in range(len(lines)):
            line = lines[i][:-1]
            a,h,t,s = line.split()
            accounts.append(a)
            holders.append(h)
            acc_type.append(t)
            if acc_no==a:
                p = int(s)
                if p >= withdraw:
                    amt.append(p-withdraw)
                    print(f"\nAmount of {withdraw} was withdrawn successfully from Account No: {acc_no}\n")
                else:
                 amt.append(p)   
                 print(f"\nSorry {withdraw} cannot be withdrawn as balance is only: {p}\n")
            else:
                amt.append(int(s))         

        # fo.seek(0)
        fo.close()

        fo = open('accounts.txt','wb')
        l = []
        for i in range(len(accounts)):
            l.append(f'{accounts[i]} {holders[i]} {acc_type[i]} {amt[i]}\n')

        pickle.dump(l,fo)
        fo.close()

    def balance(self):

        print("Enter account no: ", end='')
        acc_no = input()
        
        fo = open('accounts.txt','rb')
        lines = pickle.load(fo) #fo.readlines()
        
        for i in range(len(lines)):
            line = lines[i][:-1]
            a,h,t,s = line.split()

            if acc_no==a:
                print(f"\nAmount No: {acc_no} has a balance of: {int(s)}\n")
                fo.close()
                return

        fo.close()

    def display_account_list(self):
        
        fo = open('accounts.txt','rb')
        lines = pickle.load(fo) #fo.read()

        for i in range(len(lines)):
          line = lines[i][:-1]
          print(line)

        print()
        fo.close()

    def close_account(self):

        print("Enter account no: ", end='')
        acc_no = input()
        print("Are you sure u want to close the account(Y/N): ", end='')
        close = input().lower()

        if close=='n':
            return
        
        fo = open('accounts.txt','rb+')
        lines = pickle.load(fo) #fo.readlines()
        accounts, holders, acc_type, amt = [], [], [], []
        
        for i in range(len(lines)):
            line = lines[i][:-1]
            a,h,t,s = line.split()
            if acc_no==a:
                p = int(s)
                print(f"\nAccount No: {acc_no} has been successfully closed\n")   
                print(f"The amount of {p} has been withdrawn\n")
            else:
                accounts.append(a)
                holders.append(h)
                acc_type.append(t)
                amt.append(int(s))         

        fo.close()
        
        l = []
        fo = open('accounts.txt','wb')
        for i in range(len(accounts)):
            l.append(f'{accounts[i]} {holders[i]} {acc_type[i]} {amt[i]}\n')
        
        pickle.dump(l,fo)
        fo.close()

    def modify_account(self):
        print("Enter account no: ", end='')
        acc_no = input()
        print('Are your sure you want to change the name of your account(Y/N): ',end='')
        choice = input().lower()
        
        if choice=='n':
            return        

        print("Enter new name: ", end='')
        acc_name = input()
        
        fo = open('accounts.txt','rb+')
        lines = pickle.load(fo) #fo.readlines()
        accounts, holders, acc_type, amt = [], [], [], []
        
        for i in range(len(lines)):
            line = lines[i][:-1]
            a,h,t,s = line.split()
            accounts.append(a)
            acc_type.append(t)
            amt.append(s)
            if acc_no==a:
                holders.append(acc_name)
            else:
                holders.append(h)         

        fo.close()

        l = []
        fo = open('accounts.txt','wb')
        for i in range(len(accounts)):
            l.append(f'{accounts[i]} {holders[i]} {acc_type[i]} {amt[i]}\n')

        pickle.dump(l,fo)
        fo.close()

if __name__=="__main__":
    b = Bank()
    print('')
    print("                         ========")
    print("                         SBI Bank")
    print("                         ========\n")
    c = 0
    while(True):
        print("MAIN MENU")
        print("1. NEW ACCOUNT")
        print("2. DEPOSIT")
        print("3. WITHDRAWEL")
        print("4. BALANCE")
        print("5. DISPLAY ACCOUNT LIST")
        print("6. CLOSE ACCOUNT")
        print("7. MODIFY ACCOUNT")
        print("8. EXIT\n")
        print("Select your choice(1-8): ",end='')
        c = int(input())
        match c:
            case 1:
                b.create_account()
            case 2:
                b.deposit()
            case 3:
                b.withdraw()
            case 4:
                b.balance()
            case 5:
                b.display_account_list()
            case 6:
                b.close_account()
            case 7:
                b.modify_account()
            case 8:
                break