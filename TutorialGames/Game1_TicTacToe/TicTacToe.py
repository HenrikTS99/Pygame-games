TheBoard = {'1': ' ', '2': ' ', '3': ' ',
            '4': ' ', '5': ' ', '6': ' ',
            '7': ' ', '8': ' ', '9': ' '}

def printBoard(board):
    print(board['1'] + '|' + board['2'] + '|' + board['3'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['7'] + '|' + board['8'] + '|' + board['9'])


def check_for_win(board):
    if (TheBoard['1'] == TheBoard['2'] == TheBoard['3'] != ' ') \
            or (TheBoard['4'] == TheBoard['5'] == TheBoard['6'] != ' ') \
            or (TheBoard['7'] == TheBoard['8'] == TheBoard['9'] != ' '):
        return True
    elif (TheBoard['1'] == TheBoard['4'] == TheBoard['7'] != ' ') \
            or (TheBoard['2'] == TheBoard['5'] == TheBoard['8'] != ' ') \
            or (TheBoard['3'] == TheBoard['6'] == TheBoard['9'] != ' '):
        return True
    elif (TheBoard['1'] == TheBoard['5'] == TheBoard['9'] != ' ') \
            or (TheBoard['3'] == TheBoard['5'] == TheBoard['7'] != ' '):
        return True
    else:
        return False


def game():
    turn = 'X'
    count = 0

    for i in range(10):

        printBoard(TheBoard)
        print('It is your turn {player}! \n where would you like to go?'.format(player=turn))
        move = input()
        try:
            if int(move) not in range(1, 10):
                print('Please enter a number between 1-9')
                continue
        except ValueError:
            print('Please enter a number.')
            continue
        if TheBoard[move] == ' ':
            TheBoard[move] = turn
            count += 1
        else:
            print('Sorry this cell location is filled. Please choose another one.')
            continue

        if count >= 5:
            if check_for_win(TheBoard):
                printBoard(TheBoard)
                print('Game over!')
                print('Player {player} won the game!'.format(player=turn))
                break

        if count == 9:
            printBoard(TheBoard)
            print('Game over! The game is tied.')
        if turn == 'X':
            turn = '0'
        else:
            turn = 'X'

    restart = input('Do you want to restart the Game? (y/n)')
    if restart == 'y' or restart == 'Y':
        for key in TheBoard:
            TheBoard[key] = ' '
        game()


if __name__ == '__main__':
    game()
