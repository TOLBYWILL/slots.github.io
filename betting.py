import random as rand
money = float(1000)
amount = float(0)
#the bet function
def bet():
    global amount
    print('you have $', money)
    print('How much are you betting?')
    amount = float(input('$'))

#the random colors generator
def slot():
    global money, amount
    money -= amount
    colors = ["\U0001F7E5", "\U0001f7E7", "\U0001f7E8", "\U0001f7E9", "\U0001f7E6", "\U0001f7EA"]
    first = rand.randint(0, 5)
    second = rand.randint(0, 5)
    third = rand.randint(0, 5)
    print(colors[first], colors[second], colors[third])
    #Check for winning colors
    if first == second == third:
        print('You Win!!')
        amount = amount * 3
        money = money + amount
    elif first == second or second == third or third == first:
        amount = amount/2
        money = money + amount
    else:
        print('You Lost!\nSorry...')
        

#run code
print('You need at least $5000 to win')
print('if you get all of the same color, your current bet will be tripled')
print('If you get two of the same color, half your bet will be return to you')
print('but if you get three different colors, you lose the money')
while money <=5000:
    bet()
    slot()
    if money <= 0:
        print('You ran out of money...')
        break
    if money >= 5000:
        print('YYOOOOUUUUU WWWWIIIIINNNNN!!!!!!!!!!!!!')
        print('Good Job!')
        break