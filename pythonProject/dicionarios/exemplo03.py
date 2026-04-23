dic = {
    'A': 1,
    'B': 2
}

print(dic.get('C'))

if dic.get('C') is None:
    print('Não existe')
else:
    print(dic.get('C'))

print(dic)
dic.pop('B')
print(dic)

dic.update({'A': 3})
print(dic)