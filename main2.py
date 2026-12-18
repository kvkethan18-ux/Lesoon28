print('  12 binary = ', bin(12)[2:], '  bit 2:  ', (12 >> 2) & 1,  '  bit 1:   ', (12 >> 1) & 1)
print('  7 binary = ', bin(7)[2:], '  bit 2:  ', (7 >> 2) & 1,  '  bit 1:   ', (7 >> 1) & 1)


n = int(input(' eneter a number:        '))
print('     binary: ', bin(n)[2:])
guess = input('what is the bit2 of this number')
print(n, 'bit 2 = ', (n >> 2) & 1, 'your guess:         ', guess, ' :) ')