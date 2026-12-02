sequence = list('roygbv')

def sort_instruction(instruction):
    def find_dist(start_pos, letter):
        new_pos = sequence.index(letter)
        if start_pos < new_pos:
            return new_pos - start_pos
        elif start_pos == new_pos:
            return len(sequence)
        elif start_pos > new_pos:
            return len(sequence) - start_pos + new_pos

    start_pos = 0 ; new_ins = []
    while len(instruction) > 0:
        distances = [find_dist(start_pos, i) for i in instruction]
        max_dist = max(distances)
        move_idx = distances.index(max_dist)
        new_ins.append(instruction[move_idx]) ; instruction.pop(move_idx)
    return new_ins

with open('2026/data/2.txt', 'r') as infile:
    sorted_instruction = sort_instruction(list(infile.read()))
   
travel = 0 ; last_pos = 0
for ins in sorted_instruction:
    relative_pos = sequence.index(ins)
    if relative_pos > last_pos:
        travel += relative_pos - last_pos
    else:
        travel += len(sequence) - last_pos + relative_pos
    last_pos = relative_pos
print(travel)


## VISUALIZATION
# import sys
# from shutil import get_terminal_size
# from time import sleep

# sequence = list("roygbv")


# def sort_instruction(instruction, delay=0.01):
#     def find_dist(start_pos, letter):
#         new_pos = sequence.index(letter)
#         if start_pos < new_pos:
#             return new_pos - start_pos
#         if start_pos == new_pos:
#             return len(sequence)
#         return len(sequence) - start_pos + new_pos

#     start_pos = 0
#     new_ins = []
#     top = instruction.copy()
#     slots = list(range(len(instruction)))

#     terminal = get_terminal_size()
#     animate = sys.stdout.isatty() and terminal.columns >= 4 and terminal.lines >= 8

#     width = max(1, terminal.columns - 3)
#     total_rows = max(1, (len(top) + width - 1) // width)
#     rows = min(total_rows, max(1, (terminal.lines - 6) // 2))
#     page_size = rows * width
#     frame_height = 2 * (rows + 2)

#     def block(label, letters, focus, selected=None):
#         start = (focus // page_size) * page_size
#         if rows < total_rows:
#             first_row = start // width + 1
#             last_row = min(first_row + rows - 1, total_rows)
#             label = f"{label} (rows {first_row}-{last_row} of {total_rows})"

#         title = f"- {label} "[:width]
#         lines = ["+" + title.ljust(width, "-") + "+"]

#         for row_start in range(start, start + page_size, width):
#             row = letters[row_start:row_start + width]
#             if selected is not None and row_start <= selected < row_start + len(row):
#                 row[selected - row_start] = "█"
#             lines.append("|" + "".join(row).ljust(width) + "|")

#         lines.append("+" + "-" * width + "+")
#         return lines

#     def draw(focus=0, selected=None, *, redraw=True):
#         lines = block("Raw Instruction", top, focus, selected)
#         lines += block("Sorted Instruction", new_ins, max(0, len(new_ins) - 1))

#         if redraw:
#             print(f"\033[{frame_height}F", end="")  # Return to the top of the frame.
#         print("\n".join(f"\033[2K{line}" for line in lines), flush=True)

#     if animate:
#         draw(redraw=False)

#     while instruction:
#         distances = [find_dist(start_pos, letter) for letter in instruction]
#         max_dist = max(distances)
#         move_idx = distances.index(max_dist)
#         slot = slots.pop(move_idx)

#         if animate:
#             draw(focus=slot, selected=slot)
#             sleep(delay)

#         new_ins.append(instruction.pop(move_idx))
#         top[slot] = " "

#         if animate:
#             draw(focus=slot)
#             sleep(delay)

#     return new_ins


# with open("2026/data/2.txt") as infile:
#     sorted_instruction = sort_instruction(list(infile.read().strip()))

# travel = 0
# last_pos = 0

# for ins in sorted_instruction:
#     relative_pos = sequence.index(ins)
#     if relative_pos > last_pos:
#         travel += relative_pos - last_pos
#     else:
#         travel += len(sequence) - last_pos + relative_pos
#     last_pos = relative_pos

# print(travel)