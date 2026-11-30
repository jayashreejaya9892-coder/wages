amt=int(input("Enter amount:"))

if (amt<=2000):
    discount=(amt*5)/100
elif(amt<=5000):
    discount=(amt*10)/100
else:
    discount=(amt*15)/100

finalamount=amt-discount

print("Amount:",amt)
print("Discount:",discount)
print("Final amount:",finalamount)