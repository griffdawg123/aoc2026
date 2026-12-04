#!/usr/bin/python
from ansible.module_utils.basic import AnsibleModule

def find_squares(matrix):
    num_squares = 0

    rows = len(matrix)
    cols = len(matrix[0])
    
    for row in range(rows-1): # can't have a square with top left 
        for col in range(cols-1): # on last row or col
            if matrix[row][col] == ".":
                continue
            # for candidate in range(col+1, cols):
            #     if matrix[row][candidate] == ".":
            #         continue
            #     side_length = candidate - col
            #     if row + side_length >= rows or col + side_length >= cols:
            #         continue
            #     if matrix[row + side_length][col] == "#" and matrix[row + side_length][col + side_length] == "#":
            #         num_squares += 1
            # we have the tree, find the next one down and right
            #print(f"Found a tree at {row} {col}")
            for cr in range(row, rows):
                for cc in range(col+1, cols):
                    if matrix[cr][cc] == "." or (cr == row and cc == col):
                        # didn't find a tree
                        # #print(matrix[cr][cc])
                        continue

                    #print(cr, cc)
                    offset = (cr - row, cc - col)
                    dot_prod = (offset[1], -offset[0])
                    #print(offset, dot_prod)

                    # assert that the orthogonal diagonals are equal
                    bl = (row + dot_prod[0], col + dot_prod[1])
                    br = (cr + dot_prod[0], cc + dot_prod[1])
                    
                    if not all(0 <= r < rows and 0 <= c < cols for r, c in (bl, br)):
                        continue


                    if matrix[row+dot_prod[0]][col+dot_prod[1]] == "#" and matrix[cr+dot_prod[0]][cc+dot_prod[1]] == "#":
                        #print(f"Found a square with corners: TL({row}, {col}), TR({cr}, {cc}), BL({row+dot_prod[0]}, {col+dot_prod[1]}), BR({cr+dot_prod[0]}, {cc+dot_prod[1]})")
                        num_squares += 1
    return num_squares

def main():
    module = AnsibleModule(
            argument_spec={"matrix": {"type": "list", "elements": "list", "required": True}},
            supports_check_mode=True,
            )
    module.exit_json(changed=False, count=find_squares(module.params["matrix"]))

if __name__ == "__main__":
    main()


'''
.#...
....#
.....
#....
...#.

(0, 1), (1, 4), (3, 0), (4, 3) - "side length" = 4
(1, 3), (-1, -3)
orthogonal distance (4, 4, 6?)


..#..
.....
#...#
.....
..#..

(0, 2), (2, 0), (2, 4), (4, 2) - "side length" = 4
orthogonal distance (4, 4, 4)

%..%..#
.......
.......
#..%..%
.......
.......
#..#..#





'''


