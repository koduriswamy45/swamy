n=16
i=1
while i<=n//2:
    if n==i**2:
       is_p_s_n=True
       break
    i=i+1
if is_p_s_n==True:
    print("it is perfect sq number")
else:
    print("is not perfect sq number")
