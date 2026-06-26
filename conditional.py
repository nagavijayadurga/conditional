'''Write a program to accept a persons salary and calculate tax based on:
•	Salary ≤ 2,50,000 → No tax 
•	2,50,001 - 5,00,000 → 5%         300000-250000=50000
•	5,00,001 - 10,00,000 → 7%    600000  -250000 350000*20/100
•	10,00,000 → 10%     1100000 -250000 850000*30/100'''
salary=int(input("enter salary: "))
if salary>0:
    if salary<=250000:
        print("No tax")
    elif salary<=500000:
        salary=salary-250000
        salary=(salary*5)/100
        print("5% tax ",salary)
    elif salary<=1000000:
        salary=salary-250000
        salary=(salary*7)/100
        print("7% tax: ",salary)
    elif salary>1000000:
        salary=salary-250000
        salary=(salary*10)/100
        print("10% tax: ",salary)
else:
    print("enter valid amount")