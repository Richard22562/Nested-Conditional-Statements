Fees_paid=float(input("Enter the amount of fees paid:"))
Classes=int(input("Enter amount of classes atended:"))
total_fees=1000
Total_classes=64
eligible_classes=0.75*64

if Fees_paid>=total_fees:
    if Classes>=eligible_classes:
        print("You are eligible for the exam")
    else:
        print("You dont have the required amount of classes")
else:
    print("You dont have enough fees paid")
