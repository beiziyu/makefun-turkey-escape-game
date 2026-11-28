"""Turkey Escape Game.
Help the turkey reach the forest before the farmer catches it.
Play: python3 main.py   (move with W A S D, Q to quit)
Demo: python3 main.py --demo   (plays a scripted escape)
Legend: T turkey, F farmer, # fence, C corn (+10), E forest exit.
"""
import sys

W, H = 12, 8
FENCES = {(3, 2), (3, 3), (3, 4), (7, 1), (7, 2), (7, 5), (5, 6)}
CORN = {(2, 5), (6, 3), (9, 2), (4, 1)}
EXIT = (10, 6)


def board(turkey, farmer, corn, moves):
    lines = ['TURKEY ESCAPE - moves left: %d  corn: %d' % (moves, 10 * (4 - len(corn)))]
    for y in range(H):
        row = ''
        for x in range(W):
            if (x, y) == turkey:
                row += 'T'
            elif (x, y) == farmer:
                row += 'F'
            elif (x, y) == EXIT:
                row += 'E'
            elif (x, y) in FENCES:
                row += '#'
            elif (x, y) in corn:
                row += 'C'
            else:
                row += '.'
        lines.append(row)
    lines.append('WASD to move, Q to quit. Reach E before the farmer reaches you.')
    return '\n'.join(lines)


def step(turkey, farmer, corn, key):
    dx, dy = {'w': (0, -1), 's': (0, 1), 'a': (-1, 0), 'd': (1, 0)}.get(key, (0, 0))
    nx, ny = turkey[0] + dx, turkey[1] + dy
    if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in FENCES:
        turkey = (nx, ny)
    corn = set(corn)
    corn.discard(turkey)
    fx, fy = farmer
    if turkey[0] > fx:
        fx += 1
    elif turkey[0] < fx:
        fx -= 1
    elif turkey[1] > fy:
        fy += 1
    elif turkey[1] < fy:
        fy -= 1
    if (fx, fy) in FENCES:
        fx, fy = farmer
    farmer = (fx, fy)
    return turkey, farmer, corn


def play(moves):
    turkey, farmer, corn = (1, 1), (10, 1), set(CORN)
    left = 20
    for key in moves:
        if left <= 0:
            break
        turkey, farmer, corn = step(turkey, farmer, corn, key)
        left -= 1
        if turkey == EXIT:
            return 'WIN', turkey, farmer, corn, left
        if turkey == farmer:
            return 'CAUGHT', turkey, farmer, corn, left
    return 'OUT OF MOVES', turkey, farmer, corn, left


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if '--demo' in args:
        demo = ['d', 'd', 's', 's', 's', 's', 'd', 'd', 'd', 'd', 'd', 's', 'd', 'd', 's']
        status, turkey, farmer, corn, left = play(demo)
        print(board(turkey, farmer, corn, left))
        print('Demo result: %s' % status)
        return 0 if status == 'WIN' else 1
    print('Welcome to Turkey Escape!')
    turkey, farmer, corn = (1, 1), (10, 1), set(CORN)
    left = 20
    while left > 0:
        print(board(turkey, farmer, corn, left))
        try:
            key = input('Move (WASD/Q): ').strip().lower()
        except EOFError:
            break
        if key == 'q':
            print('You gave up. The turkey is still on the farm.')
            return 0
        turkey, farmer, corn = step(turkey, farmer, corn, key)
        left -= 1
        if turkey == EXIT:
            print(board(turkey, farmer, corn, left))
            print('You escaped to the forest! Happy Thanksgiving!')
            return 0
        if turkey == farmer:
            print(board(turkey, farmer, corn, left))
            print('Caught by the farmer!')
            return 0
    print('Out of moves - the farmer is closing in.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
