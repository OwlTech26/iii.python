# === Tic Tac Toe Game ===
import os

SCREEN_ROW = 3
SCREEN_SIZE = SCREEN_ROW**2
WIN_COND = 4 if SCREEN_ROW > 3 else 3
GAME_SCREEN = "   |" * (SCREEN_ROW - 1) + "   "
GAME_LUT = [" "] * SCREEN_SIZE

# Global variable access
def read_screen_row():
    return SCREEN_ROW

def global_read():
    global SCREEN_ROW
    global SCREEN_SIZE
    global WIN_COND
    global GAME_SCREEN
    global GAME_LUT

    return {"screen_row":SCREEN_ROW, "screen_size":SCREEN_SIZE, "win_cond":WIN_COND, "game_screen":GAME_SCREEN, "game_lut":GAME_LUT}

def global_update(screen_row):
    global SCREEN_ROW
    global WIN_COND
    global SCREEN_SIZE
    global GAME_SCREEN
    global GAME_LUT
    SCREEN_ROW = screen_row
    WIN_COND = 4 if SCREEN_ROW > 3 else 3
    SCREEN_SIZE = SCREEN_ROW**2
    GAME_SCREEN = "   |" * (SCREEN_ROW - 1) + "   "
    GAME_LUT = [" "] * SCREEN_SIZE

    return

def display_game_header(screen_size):
    print(f' === Tic Tac Toe Game ({screen_size}x{screen_size})=== \n')
    return

def select_board():
    screen_row_curr = read_screen_row()
    display_game_header(screen_row_curr)
    board_sel = 'default'
    sel_valid = False
    while sel_valid == False:
        board_sel = input("Select Board Size: 1-3x3 or 2-5x5: ")
        if board_sel.isdigit() == True and int(board_sel) in range(1,3):
            new_screen_row = 3 if board_sel == '1' else 5
            sel_valid = True
            if new_screen_row != screen_row_curr:
                global_update(new_screen_row)
    return

def refresh_display_row(game_screen, game_lut, row):
    screen_row = read_screen_row()
    lut_ofs = row * screen_row
    for i in range(0, screen_row):
        idx = 4*i+1
        if game_lut[lut_ofs + i] != ' ' and game_lut[lut_ofs + i] != game_screen[idx]:
            game_screen = game_screen[:idx] + game_lut[lut_ofs + i] + game_screen[idx+1:]
    
    return game_screen

def generate_help_screen():
    help_lut = list(range(1, 25+1))
    help_lut = list(map(lambda x: str(x), help_lut))
    help_row = ""
    help_screen = []
    align = 1 if SCREEN_ROW == 3 else 2
    for cell in help_lut:
        if int(cell) < 10:
            help_row += " "*align + cell + " |"
        else:
            help_row += " " + cell + " |"
        if int(cell) % SCREEN_ROW == 0:
            help_screen.append(help_row[0:len(help_row)-2])
            help_row = ""
    
    return help_screen

def display(help_screen):
    os.system('cls')

    game_globals = global_read()
    screen_row = game_globals["screen_row"]
    display_game_header(screen_row)
    splitter_ext = "" if screen_row == 3 else "-"*5
    splitter = "-" * (4 * (screen_row - 1) + 3)
    for row in range(0, screen_row):
        game_screen = refresh_display_row(game_globals["game_screen"], game_globals["game_lut"], row)
        print(game_screen + "     " + help_screen[row])
        if (row < screen_row-1):
            print(splitter + "     " + splitter + splitter_ext)
    
    return

def user_input():
    game_globals = global_read()
    screen_size = game_globals["screen_size"]
    game_lut = game_globals["game_lut"]
    sel_valid = False
    while sel_valid == False:
        choice = input("Select (1-%d): " % (screen_size))
        if choice.isdigit() == True and int(choice) in range(1,screen_size+1) and game_lut[int(choice)-1] == ' ':
            sel_valid = True
        else:
            print("Invalid input range or already marked!")
    
    return int(choice)

def update_screen(idx, ch):
    game_globals = global_read()
    game_lut = game_globals["game_lut"]
    if idx <= game_globals["screen_size"] and game_lut[idx-1] == ' ':
        game_lut[idx-1] = ch.upper()[0:1]

def check_row(last_sel, game_lut):
    game_globals = global_read()
    screen_row = game_globals["screen_row"]
    idx_ofs = int((last_sel-1) / screen_row) * screen_row
    match = []
    for idx in range(idx_ofs, idx_ofs+screen_row):
        if game_lut[idx] == game_lut[last_sel-1]:
            match.append(idx)
        elif len(match) != 0:
            match = []
        else:
            pass
        if len(match) == game_globals["win_cond"]:
            mark_winner(last_sel, game_lut, match)
            return True
    return False
        
def check_col(last_sel, game_lut):
    game_globals = global_read()
    screen_row = game_globals["screen_row"]
    idx_ofs = (last_sel-1) % screen_row
    match = []
    for idx in range(idx_ofs, idx_ofs+(screen_row-1)*screen_row+1, screen_row):
        if game_lut[idx] == game_lut[last_sel-1]:
            match.append(idx)
        elif len(match) != 0:
            match = []
        else:
            pass
        if len(match) == game_globals["win_cond"]:
            mark_winner(last_sel, game_lut, match)
            return True
    return False

def mark_winner(last_sel, game_lut, match):
    mark_sel = '0' if game_lut[last_sel-1] == 'O' else '#'
    for idx in match:
        game_lut[idx] = mark_sel

def match_diag(last_sel, game_lut, diag):
    if last_sel in diag:
        game_globals = global_read()
        match = []
        for idx in diag:
            if game_lut[idx-1] == game_lut[last_sel-1]:
                match.append(idx-1)
            elif len(match) != 0:
                match = []
            else:
                pass
            if len(match) == game_globals["win_cond"]:
                mark_winner(last_sel, game_lut, match)
                return True
    
    return False

def check_diag(last_sel, game_lut):
    screen_row = read_screen_row()
    if screen_row == 3:
        if (game_lut[last_sel-1] == game_lut[0] and game_lut[last_sel-1] == game_lut[-1]) == True:  # Check LR Diagonal
            mark_winner(last_sel, game_lut, [0,4,8])
            return True
        elif (game_lut[last_sel-1] == game_lut[2] and game_lut[last_sel-1] == game_lut[6]) == True: # Check RL Diagonal
            mark_winner(last_sel, game_lut, [2,4,6])
            return True
        else:
            pass
    elif screen_row == 5:
        lr_diag_main = [1,7,13,19,25]
        rl_diag_main = [5,9,13,17,21]
        lr_diag1 = [2,8,14,20]
        lr_diag2 = [6,12,18,24]
        rl_diag1 = [4,8,12,16]
        rl_diag2 = [10,14,18,22]
        diags_check = [lr_diag_main, rl_diag_main, lr_diag1, lr_diag2, rl_diag1, rl_diag2]
        for diag in diags_check:
            if match_diag(last_sel, game_lut, diag) == True:
                return True
    else:
        pass
        
    return False
        

def eval_results(last_sel):
    game_globals = global_read()
    game_lut = game_globals["game_lut"]
    return (check_row(last_sel, game_lut) or check_col(last_sel, game_lut) or check_diag(last_sel, game_lut))

def check_board_full():
    game_globals = global_read()
    return (' ' in game_globals["game_lut"])

# Main Program
select_board()
player_sel = 0
player = {0:'X', 1:'O'}
game_cont = True
help_screen = generate_help_screen()
display(help_screen)
while game_cont == True:
    print(f'\n--- Player {player_sel+1}. ({player[player_sel]}) Turn ---')
    sel_mark = user_input()
    update_screen(sel_mark, player[player_sel])
    display(help_screen)
    if eval_results(sel_mark) == True:
        display(help_screen)
        print(f'Player {player_sel+1}. ({player[player_sel]}) WINS!')
        game_cont = False
    elif check_board_full() == False: # Full Board
        print("The board is FULL, DRAW!")
        game_cont = False
    else:
        player_sel ^= 1
