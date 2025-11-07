emp=0
while(emp<10):
    emp=int(input("Enter employee id -> "))
    emp1=['101','102','103','104','105','106','107','108','109','110']
    if emp == 101:
        print("EMPLOYEE NAME: Bhavesh Kishor Burile")
    elif emp == 102:
        print("EMPLOYEE NAME: Kunal Bobade")
    elif emp == 103:
        print("EMPLOYEE NAME: Devanshu Aaglwe")
    elif emp == 104:
        print("EMPLOYEE NAME: Yogendra Yadav")
    elif emp == 105:
        print("EMPLOYEE NAME: Sahil Fusate")
    elif emp == 106:  
        print("EMPLOYEE NAME: Vansh Hande")
    elif emp == 107:
        print("EMPLOYEE NAME: Gourav Dhawas")
    elif emp == 108:
        print("EMPLOYEE NAME: Dhananjay Thakre")
    elif emp == 109:
        print("EMPLOYEE NAME: Lalit Yadav")
    elif emp == 110:
        print("EMPLOYEE NAME: Parul Sondawale")
    else:
        print("INVALID EMPLOYEE ID")
        break

    print("Enter employee salary details")
    basic_salary=int(input("Enter Basic Salary -> "))
    hra=int(input("Enter HRA (House Rent Allowance) -> "))
    da=int(input("Enter DA (Dearness Allowance) -> "))
    ta=int(input("Enter TA (Travel Allowance) -> "))
    bonus=int(input("Enter Bonus -> "))

    salary=basic_salary+hra+da+ta+bonus
    print(f"{emp} Employee Total Salary is -> {salary}")
    if salary>100000000:
        print("INVALID SALARY")
        break
    if salary>10000000:
        tax=salary*15/100
        print(f"Tax to be paid by employee is -> {tax}")
    elif salary>5000000:
        tax=salary*12/100
        print(f"Tax to be paid by employee is -> {tax}")
    elif salary>3000000:
        tax=salary*10/100
        print(f"Tax to be paid by employee is -> {tax}")
    elif salary>1500000:
        tax=salary*10/100
        print(f"Tax to be paid by employee is -> {tax}")
    else:
        print("No tax to be paid")
    sal=salary-tax
    print(f"Employee salary after tax deduction is -> {sal}")
    if salary>10000000:
        print(f"CONGRATS {emp1} EXTRA ORDINARY PERFORMANCE ")
    elif salary>7000000:
        print(f"OUTSTANDING PERFORMANCE {emp1} ")
    elif salary>5000000:
        print(f"EXCELLENT PERFORMANCE {emp1} ")
    elif salary>3000000:
        print(f"VERY GOOD PERFORMANCE {emp1} ")
    elif salary>1000000:
        print(f"GOOD PERFORMANCE {emp1} ")
    elif salary>500000:
        print(f"AVERAGE PERFORMANCE {emp1} ")
    elif salary<100000:
        print(f"BELOW AVERAGE PERFORMANCE {emp1} ")
    elif salary<50000:
        print(f"NEEDS IMPROVEMENT {emp1} ")