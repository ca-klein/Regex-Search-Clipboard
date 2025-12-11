
# AIST 2120, Programing Assignment 2
# 09/18/2021



print('------------------------------------'.center(60))
print('---          AIST 2120           ---'.center(60))
print('---   Programing Assignment 2   ---'.center(60))
print('---         RegExinator        ---'.center(60))
print('------------------------------------'.center(60))
print()
print()
print('*** REGXINATOR: Phone Numbers, Emails and Dates ***' .center(60))
print()


import pyperclip, re, sys

#--------------------------------------------------------------------------

dateReg = re.compile(r'[\d]{1,2}\/[\d]{1,2}\/[\d]{4}')

emailReg = re.compile(r"[a-zA-Z0-9]+@[a-zA-Z]+\.[a-zA-Z]{3}")

phoneReg = re.compile((r'''\([\d]{3}\)|[\d]{3} #Finds (XXX) and XXX format 
                      [-]{1}
                      [\d]{3}
                      -
                      [\d]{4}'''),re.VERBOSE)


 
#--------------------------------------------------------------------------
#Finds Emails from pyperclip email must have an @ and valid domain

info = str(pyperclip.paste())           

matchlist = [] #list to store other regex list
emailList = [] 


matchObject = emailReg.findall(info)

print()
print('Emails:')

for x in matchObject:
    emailList.append(x)

print(emailList)

if emailList != []:
    matchlist.append(emailList)
   
print()

#--------------------------------------------------------------------------
# Finds Phone numbers using the (xxx)-xxx-xxxx format 

info = str(pyperclip.paste())       

phoneList = []

matchObject = phoneReg.findall(info)


print()
print('Phone numbers:')

for x in matchObject:
    phoneList.append(x)


print(phoneList)

if phoneList != []:
    matchlist.append(phoneList)

print()


#--------------------------------------------------------------------------
#Finds Dates from pyperclip using only the XX/XX/XXX format

info = str(pyperclip.paste())   

dateList = []

matchObject = dateReg.findall(info)

print()
print('Dates:')

for x in matchObject:
    dateList.append(x)
 
    
print(dateList)

if dateList != []:
    matchlist.append(dateList)
    
print()
#--------------------------------------------------------------------------

print("Copied all matches to clipboard:")

copy = []

for x in phoneList:
    copy.append(x)

for x in dateList:
    copy.append(x)

for x in emailList:
    copy.append(x)

pyperclip.copy(("\n").join(copy))

#--------------------------------------------------------------------------

print()
for x in matchlist:
    print(*x,sep = " \n")

if matchlist == []:
    print("No phonenumber's, dates, or emails found in clipboard.")

    
#--------------------------------------------------------------------------

print()
print('--------------------------------'.center(60))
print('---    End Programing Assignment 2    ---'.center(60))
print('--------------------------------'.center(60))

#--------------------------------------------------------------------------

user_exit = input("Press enter to exit: ")

if user_exit == "":
    sys.exit()

