import pygame
import random

width = 800
height = 800
GRID_SIZE = 4 
tile_size = width // GRID_SIZE # 정수 연산을 위해 // 사용
tile_margin = 3
bg_color = (187, 173, 160)
TILE_COLORS = {
    0: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}
DEFAULT_TILE_COLOR = (60, 58, 60)

# pygame setup
def draw_cell(screen, row, col, value):
    rect = pygame.Rect(
        col * tile_size + tile_margin,
        row * tile_size + tile_margin, 
        tile_size - tile_margin * 2,
        tile_size - tile_margin * 2
    )

    try:
        cell_color = TILE_COLORS[value]
    except KeyError:
        cell_color = DEFAULT_TILE_COLOR

    pygame.draw.rect(screen, cell_color, rect)
    
    if value != 0:
        text_screen = font.render(str(value), True, (0, 0, 0))
        cell_x = rect.centerx - (text_screen.get_width() // 2)
        cell_y = rect.centery - (text_screen.get_height() // 2)
        screen.blit(text_screen, (cell_x, cell_y))

def rotate(is_cw, board_map):
    if is_cw:
        return [list(r) for r in zip(*board_map[::-1])]
    return [list(r) for r in zip(*board_map)][::-1]

def merge_row(board_row):
    org_len = len(board_row)
    temp_row = [v for v in board_row if v != 0]
    new_row = []
    skip_merge = False 

    for i in range(len(temp_row)):
        if skip_merge:
            skip_merge = False
            continue

        if i + 1 < len(temp_row) and temp_row[i] == temp_row[i+1]: 
            new_row.append(temp_row[i] * 2)
            skip_merge = True
        else:
            new_row.append(temp_row[i])

    while len(new_row) < org_len:
        new_row.append(0)
    return new_row

def rotate_merge(rot_time, board_map):
    rotated_map = board_map
    # cw
    for _ in range(rot_time):
        rotated_map = rotate(True, rotated_map)
    # merge
    new_board = []
    for row in rotated_map:
        new_row = merge_row(row)
        new_board.append(new_row)
    # ccw
    for _ in range(rot_time):
        new_board = rotate(False, new_board)
    return new_board

def render_board(screen, board_map):
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            draw_cell(screen, row, col, board_map[row][col])

def handle_key(key_event, board_map):
    new_board = None
    match key_event:
        case pygame.K_LEFT:
            new_board = rotate_merge(0, board_map)
        case pygame.K_RIGHT:
            new_board = rotate_merge(2, board_map)
        case pygame.K_UP:
            new_board = rotate_merge(3, board_map)
        case pygame.K_DOWN:
            new_board = rotate_merge(1, board_map)
    return new_board

def spawn_tile():
    empty_cells = []
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            if board_map[r][c] == 0:
                empty_cells.append([r, c])

    if empty_cells:
        r, c = random.choice(empty_cells)
        v = random.choices([2, 4], weights=[0.9, 0.1])[0]
        board_map[r][c] = v 
    
if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont('Arial', 60, True)
    running = True

    board_map = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    spawn_tile()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    running = False
                else:
                    old_board = [row[:] for row in board_map]
                    new_board = handle_key(event.key, board_map)
                    if new_board is not None:
                        board_map = new_board
                        if old_board != board_map:
                            spawn_tile()

        screen.fill(bg_color)
        render_board(screen, board_map)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()