grid = [
    ['S' ,'#' , '#' , '#'] ,
    ['*' ,'*' , '*' , '#'] ,
    ['#' ,'#' , '*' , '#'] ,
    ['#' ,'#' , 'T' , '*'] 
    
]
for i  ,  row in enumerate(grid):
    for j  , char in enumerate(row):
        if char == 'S':
            print(f"Start found at {(i, j)}")
        elif char =='T':
            print(f'Task found at {(i , j)}')
    
    