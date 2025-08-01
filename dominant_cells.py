grid=[
    [4, 4, 5],
    [4, 3, 6], 
    [7, 8, 9],
]

def dominant_cells(grid):
    # An empty variable for the number of dominant cells
    num_of_dominant=0

    # Define a function to give it the coordination of the cell and return its neighbors
    def find_neighbors(list_index, cell_index):

        # A list of neighbors cells
        list_neighbors=[]

        # Check the cell's list (top, bottom, middle)

        if list_index==0: # The cell at the top
            
            if cell_index==0 or cell_index==2: # The cell at the corners of the top

                list_neighbors.append(grid[0][1]) # Add the cell at the middle as a neighbor
                list_neighbors.append(grid[1][cell_index]) # Add the cell under as a neighbord

            else: # Else that mean that the cell is at the middle of the top

                list_neighbors.append(grid[0][0]) # Here we a add the top corner at the left
                list_neighbors.append(grid[0][2]) # Here we a add the top corner at the right
                list_neighbors.append(grid[1][1]) # Add the cell under


        elif list_index==1: # The cell at the middle
            
            if cell_index==0 or cell_index==2: # Check if the cell at the sides of the middle
                
                list_neighbors.append(grid[1][1]) # Add the cell at the middle as a neighbor
                list_neighbors.append(grid[0][cell_index]) # Add the cell above as a neighbor
                list_neighbors.append(grid[2][cell_index]) # Add the cell under as a neighbor
                
            else: # Else that mean that the cell is at the center

                list_neighbors.append(grid[0][1]) # Add the cell above as a neighbor
                list_neighbors.append(grid[2][1]) # Add the cell under as a neighbor
                list_neighbors.append(grid[1][0]) # Add the cell at the left
                list_neighbors.append(grid[1][2]) # Add the cell at the right


        else: # The cell is at the bottom
            
            if cell_index==0 or cell_index==2: # The cell at the corners of the bottom

                list_neighbors.append(grid[2][1]) # Add the cell at the middle as a neighbor
                list_neighbors.append(grid[1][cell_index]) # Add the cell above as a neighbor

            else: # Else that mean that the cell is at the middle of the bottom
                
                list_neighbors.append(grid[2][0]) # Here we a add the bottom corner at the left
                list_neighbors.append(grid[2][2]) # Here we a add the bottom corner at the right
                list_neighbors.append(grid[1][1]) # Add the cell above

        # Check if the cell is bigger than all the neighbors
        for num in list_neighbors:
            if num>=grid[list_index][cell_index]:
                return False # If just one of the neighbors bigger than the cell or equal it the function will return False
            
        


    # For loop to check every cell is it dominant 
    for list in grid:
        for cell in list:
            if find_neighbors(grid.index(list), list.index(cell))==False:
                continue
            else:
                num_of_dominant+=1

    # Return the total of dominant cells
    return num_of_dominant

# Print the grid horizontally to see
for list in grid:
    print(list)

# Call the function
print(dominant_cells(grid))



        