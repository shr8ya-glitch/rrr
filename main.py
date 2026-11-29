input("XOR with 0 gives back the same number.Press Enter")
print("5^0=",5^0)
print("9^0=",9^0)

input("XOR with same number gives output 0.Press Enter.")
print("5^5=",5^5)
print("9^9=",9^9)

n=int(input("Enter the number:"))
print("3^n^3=",3^n^3)

input("XOR number pairs cancel each other, odd remains.Press Enter.")
print("list=[2,3,4,3,2]")
print("Odd occuring=2^3^4^3^2=",2^3^4^3^2)

input("XOR all pairs cancel,odd occuring ones remain. Press Enter.")
n=int(input("Enter the number:"))
if n&1:
    print("",n,"binary:",bin(n)[2:],"bit 0 is on")
else:
    print("",n,"binary:",bin(n)[2:],"bit 0 is off")