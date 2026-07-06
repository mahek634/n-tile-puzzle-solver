####################################################
#
# TASK 2: n-Tile Puzzle
# Please fill in your 8-digit Student Registration Number below
SRN='24108199'


empty_slot_symbol = '_'

def row_col_from_tile (dimensions,tile_label,state) :
    columns = dimensions // 10

    slot_number = state.index(tile_label)

    row = slot_number // columns
    column = slot_number % columns

    return (row, column)


def distance (dimensions,candidate,goal) :
   total_distance = 0

   for tile in candidate:
       if tile != empty_slot_symbol:
           candidate_row, candidate_col = row_col_from_tile(dimensions, tile, candidate)
           goal_row, goal_col = row_col_from_tile(dimensions, tile, goal)

           row_difference = candidate_row - goal_row
           col_difference = candidate_col - goal_col

           tile_distance = (row_difference ** 2 + col_difference ** 2) ** 0.5

           if tile_distance < 0.001:
               tile_distance = 0

           total_distance = total_distance + tile_distance

   return total_distance


def row_col_to_slot_number (columns,rows) :
    slot_dictionary = {}

    slot_number = 0

    for row in range(rows):
        for column in range(columns):
            slot_dictionary[(row, column)] = slot_number
            slot_number = slot_number + 1

    return slot_dictionary




