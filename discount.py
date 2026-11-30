amt=int(input("Enter amount:"))

if (amt<=2000):
    discount=(amt*5)/100
elif(amt<=5000):
    discount=(amt*10)/100
else:
    discount=(amt*15)/100

discountedamount=amt-discount
gst=discountedamount*0.05

finalamount=discountedamount+gst

print("Amount:",amt)
print("Discount:",discount)
print("Discounted amount:",discountedamount)
print("GST:",gst)
print("Final amount:",finalamount)