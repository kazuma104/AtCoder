K = int(input())
 
seven = "7"
 
for i in range(1,10000):
	if int(seven*i) % K == 0:
		print(i)
		break