import sys
import shutil


def gotoxy(x, y):
    sys.stdout.write(f"\033[{y};{x}H")
    sys.stdout.flush()


def limpiar_pantalla():
    sys.stdout.write("\033[H\033[2J\033[3J")
    sys.stdout.flush()


def terminal_cols():
    return shutil.get_terminal_size((120, 40)).columns


def center_start_x(width):
    cols = terminal_cols()
    return max(1, (cols - width) // 2)


def center_text_x(text, frame_width):
    start_col = center_start_x(frame_width)
    inner_width = frame_width - 2
    return start_col + 1 + max(0, (inner_width - len(text)) // 2)


class Frame:
    def __init__(self, start_col, start_row, width, height, ansi_color="\033[1;37m", centered=False):
        self.original_start_col = start_col
        self.start_col = start_col
        self.start_row = start_row
        self.width = width
        self.height = height
        self.ansi_color = ansi_color
        self.centered = centered

    def recalculate(self):
        if self.centered:
            self.start_col = center_start_x(self.width)
        else:
            self.start_col = self.original_start_col

    def draw(self):
        self.recalculate()

        sys.stdout.write(self.ansi_color)

        for col_index in range(self.start_col, self.start_col + self.width):
            gotoxy(col_index, self.start_row)
            sys.stdout.write("─")
            gotoxy(col_index, self.start_row + self.height)
            sys.stdout.write("─")

        for row_index in range(self.start_row, self.start_row + self.height):
            gotoxy(self.start_col, row_index)
            sys.stdout.write("│")
            gotoxy(self.start_col + self.width, row_index)
            sys.stdout.write("│")

        gotoxy(self.start_col, self.start_row)
        sys.stdout.write("┌")
        gotoxy(self.start_col + self.width, self.start_row)
        sys.stdout.write("┐")
        gotoxy(self.start_col, self.start_row + self.height)
        sys.stdout.write("└")
        gotoxy(self.start_col + self.width, self.start_row + self.height)
        sys.stdout.write("┘")

        sys.stdout.write("\033[0m")
        sys.stdout.flush()