####################################################
#
# TASK 2: n-Tile Puzzle
# Please fill in your 8-digit Student Registration Number below
SRN='24108199'
####################################################

####################################################
# SECTION A
# DO NOT CHANGE THIS SECTION
#

empty_slot_symbol = '_'

#
# END OF SECTION A
#####################################################


#####################################################
# SECTION B
# IMPLEMENT THESE FUNCTIONS
#
#
def row_col_from_tile (dimensions,tile_label,state) :
# Returns the row number and column number of the tile
# in a tile puzzle frame, given the state of
# the puzzle as a character string
#
# dimensions is a 2 digit integer specifying
# the dimensions of the grid
# 33 means 3 columns by 3 rows
# 34 means 3 columns by 4 rows
# and so on
#
# tile_label is the letter that appears on the
# tile we are trying to locate
#
# the function returns a pair (a 2-tuple) with the
# first value being the tile's row number and the
# second being its column number
#
# you will need to use this function when calculating
# distances between states
#
    columns = dimensions // 10

    slot_number = state.index(tile_label)

    row = slot_number // columns
    column = slot_number % columns

    return (row, column)


def distance (dimensions,candidate,goal) :
# Provides a measure of the 'distance' between candidate
# and goal states that can be used as a heuristic
#
# For each tile (but NOT the empty slot)
#     measure the 'as the crow flies' (straight line) distance
#     between its position in the candidate state and its
#     position in the goal state
#     Record any distance less than 0.001 as zero
#     (there will be as many distances as there are tiles)
# If all of the distances are recorded as zero
#    return zero
# otherwise
#    return the sum of the non-zero distances
#
# dimensions is a 2 digit integer specifying
# the dimensions of the grid
# 33 means 3 columns by 3 rows
# 34 means 3 columns by 4 rows
# and so on
#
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
    # columns, rows are the dimensions of the puzzle grid
    #
    # this function returns a dictionary mapping row and
    # column numbers to slot numbers in the puzzle grid
    #
    # the key to each data item in the dictionary is
    # a (row,column) pair
    # the linked data item is a slot number
    #
    # for example, the top left slot in the grid has
    # coordinates (0,0) and its slot number is 0
    #
    # this function is used by the tile puzzle
    # program to move tiles in puzzle grids where
    # the number of columns and rows are different
    # (non-square grids)
    #
    
    slot_dictionary = {}

    slot_number = 0

    for row in range(rows):
        for column in range(columns):
            slot_dictionary[(row, column)] = slot_number
            slot_number = slot_number + 1

    return slot_dictionary




