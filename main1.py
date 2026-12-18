input('a set with n elements will have 2^n subsets. press enter')
print('     3 elements   2^3', 2**3, 'subsets')
print('mask 5 binary = ', bin(5)[2:], '  select positions 0 and 2')

n = int(input('enter a number of elements'))
guess = input('guess how many subsets will be present')
print(n, 'ELEMENTS substes:                                 ', 2**n,                    'your guess:                        ', guess)
