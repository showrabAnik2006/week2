StudentNumber = int(input("Enter your student number: "))
if StudentNumber==0:
    print("No student data to process.")
else:
    sum=0
    Max=-1
    Min=101
    fail=0
    A_Plus=0
    array=[""] * (StudentNumber + 1)
    for i in range(1, StudentNumber+1):
        Name = input("Enter your name: ")
        Number = int(input("Enter your marks: "))
        

        while True:
            if Number<0 or Number>100:
                Number=int(input("Invalid marks. Please enter marks between 0 and 100: "))
            else:
                break
        if Number>Max:
            Max=Number
            NameMax=Name
        if Number<Min:
            Min=Number
            NameMin=Name
        sum += Number   
        if Number>=80:
            array[i]="A+"
            A_Plus+=1
        elif Number>=70:
            array[i]="A"
        elif Number>=60:
            array[i]="A-"
        elif Number>=50:        
            array[i]="B"
        elif Number>=40:
            array[i]="C"
        elif Number>=33:
            array[i]="D"
        else:
            fail+=1
            array[i]="F"
        
    if StudentNumber>0:
        average = sum / StudentNumber
    print(f"grade of the students are: {array[1]}",end="")
    for i in range(2, StudentNumber+1):
        print(f", {array[i]} ",end="")
    print(f"\nThe average marks of the students is: {average:.2f}") 
    print(f"The highest marks is: {Max} obtained by {NameMax}")
    print(f"The lowest marks is: {Min} obtained by {NameMin}")
    print(f"The number of students who got A+ is: {A_Plus},total number of students that failed is: {fail},and pass are: {StudentNumber-fail}")
        

