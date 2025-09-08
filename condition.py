revenue=float(input("enter your revenue earned"))
expenses=float(input("Enter your expenses spent"))
if ((revenue-expenses)>0):
    print("you have made a profit of",revenue-expenses)
else:
    print("You have suffered a loss of",expenses-revenue)