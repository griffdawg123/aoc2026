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

            for candidate in range(col+1, cols):
                if matrix[row][candidate] == ".":
                    continue
                side_length = candidate - col
                if row + side_length >= rows or col + side_length >= cols:
                    continue
                if matrix[row + side_length][col] == "#" and matrix[row + side_length][col + side_length] == "#":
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



