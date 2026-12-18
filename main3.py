print(' 5 ^ 3 = ', 5 ^ 3, ' binary', bin(5^3)[2:], 'bits diff', bin(5 ^ 3). count('1'))
print(' 9 ^ 5 = ', 9 ^ 5, ' binary', bin(9^5)[2:], ' bits difff', bin(9 ^5).count('1'))


n = int(input(' enetr anumber:  '))
guess = input('guess ho many  bits differ in' + str(n) + ' and 7?')
diff = bin(n ^ 7).count('1')
print(n, '^ 7 = binary', bin(n ^ 7)[2:], '  diff bits', diff, 'your guess', guess)