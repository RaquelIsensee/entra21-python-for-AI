# fizz div por 3
# buzz div por 5
# fizbuzz div por 3 e 5
num = int(input('Digite o numero: '))

if num % 15 == 0:
    print('FizzBuzz')
elif num % 3 == 0:
    print('Fizz')
elif num % 5 == 0:
    print('Buzz')
else:
    print(num)

