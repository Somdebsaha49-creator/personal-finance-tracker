print('')
print('Hello & Welcome 👋😄 , to my Personal Finance Tracker 💰')
print('')
day=int(input('Enter the total number of days, for which you want to get your Finance Tracker: '))
print('')
di={

}
lu=[]
ls=[]
lsum=[]
s=0
total=0
while True:
    ex_re=input('Enter the reason of expenditure (Food, Travel, Shopping, Bills, etc), ⚠️ do not repeat any reason for more than one time: ')
    print('')
    for i in range(1,day+1):
        print('The Expenditure for ',ex_re,' Day ',i,' :-')
        print('')
        ex=int(input('Enter the Amount: '))
        print('')
        lu.append(ex)
        s=s+ex
    di[ex_re]=s
    lsum.append(s)
    ls.append(ex_re)
    s=0
    lu=[]
    co=int(input('Do you want to continue if so press 1, else press 0: '))
    print('')
    if co==0:
        break
for j in lsum:
    total=total+j
print('So your status till now is:- ')
print('')
print(di)
print('')
print('The Total Expenditure for ',day,' days is : ',total)
print('')
import matplotlib.pyplot as plt
ti=[]
for k in ls:
    ti.append(0)
ti1=tuple(ti)
plt.pie(lsum,labels=ls,explode=ti1,shadow=True)
plt.legend(loc="lower left")
plt.savefig('Graphimg.png')
plt.savefig('Graphimg.jpg')
plt.savefig('Graphimg.pdf')
plt.show()
print('Image Saved ✅ , please check :) ')
print('')