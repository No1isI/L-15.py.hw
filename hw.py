def cal(p,bill):
    return p-bill
p=int(input('Enter amount cutomer gave:'))
bill=int(input('Enter bill amount:'))
c = cal(p,bill)
print('Due amount:', c)