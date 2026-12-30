NGN_TO_USD = 0.00063
NGN_TO_KES = 0.082
NGN_TO_KWD = 0.0002284
NGN_TO_GHS = 0.008789

amount = float(input("Enter amount in Naira (NGN): "))

usd = amount * NGN_TO_USD
kes = amount * NGN_TO_KES
kwd = amount * NGN_TO_KWD
ghs = amount * NGN_TO_GHS

print(f"NGN {amount:,.2f} is equal to: ")
print(f"USD {usd:,.2f}")
print(f"KES {kes:,.2f}")
print(f"KWD {kwd:,.2f}")
print(f"GHS {ghs:,.2f}")
