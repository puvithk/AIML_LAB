grid = """# # # # # # # # # #
S * * # # # # # # #
# # * * * * # # # #
# # # # # * * # # #
# # # # # # * * * #
# # # # # # # # * E"""

def get_start_index(grid_list: list[list[str]]):
    for i in range(len(grid_list)):
        try:
          
            j = grid_list[i].index('S')
            return (i, j)
        except ValueError:
            
            pass
    return None 


grid_list = [i.split() for i in grid.split('\n')]

print("Grid List:")
print(grid_list)


startIndex = get_start_index(grid_list)
print("Start Index:", startIndex)



def find_path(startIndex : list[int ] , grid_list : list[list[str]]):
    def check_right(indexs : list[int] , grid_list : list[list[str]]) -> list[int] | bool:
        if grid_list[indexs[0]][indexs[1]+1] in ('*' , 'E'):
            return [indexs[0] , indexs[1]+1]
        return False 
    def check_left(indexs : list[int] , grid_list : list[list[str]])-> list[int] | bool: 
        if grid_list[indexs[0]][indexs[1]-1] in ('*' , 'E'):
            return [indexs[0] , indexs[1]-1]
        return False 
    def check_top(indexs : list[int] , grid_list : list[list[str]]) -> list[int] | bool:
        if grid_list[indexs[0]+1][indexs[1]] in ('*' , 'E'):
            return [indexs[0]+1 , indexs[1]]
        return False 
    def check_bottom(indexs : list[int] , grid_list : list[list[str]]) -> list[int] | bool:
        if grid_list[indexs[0]-1][indexs[1]] in ('*' , 'E'):
            return [indexs[0]-1 , indexs[1]]
        return False 
    
    
    
    visited = set()
    currentIndex = startIndex
    while True:
        
        if grid_list[currentIndex[0] ][currentIndex[1]] == 'E':
            print(f"The Path found : {currentIndex}")
            break
        elif check_right(currentIndex , grid_list) and tuple(check_right(currentIndex , grid_list)) not in visited :
            
            currentIndex = check_right(currentIndex , grid_list  )
            visited.add(tuple(currentIndex))
            print(f"Go right {currentIndex}")
        elif check_left(currentIndex , grid_list) and tuple(check_left(currentIndex , grid_list)) not in visited:
            currentIndex = check_left(currentIndex , grid_list)
            visited.add(tuple(currentIndex))
            print(f"Go left {currentIndex}")
        elif check_top(currentIndex , grid_list) and tuple(check_top(currentIndex , grid_list)) not in visited:
            currentIndex = check_top(currentIndex , grid_list)
            visited.add(tuple(currentIndex))
            print(f"Go top {currentIndex}")
        elif check_bottom(currentIndex , grid_list) and tuple(check_bottom(currentIndex , grid_list)) not in visited:
            currentIndex = check_bottom(currentIndex , grid_list)
            visited.add(tuple(currentIndex))
            print(f"Go bottom {currentIndex}")
        else :
            print("Path Not Found")
            break    
        print(f"{currentIndex}")
find_path(startIndex , grid_list)