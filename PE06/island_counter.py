from collections import deque
 
class IslandCounterClass:
  """Counts how many islands are on a map.
 
  The map is just a grid. "1" means land and "0" means water. Land squares
  that touch going up, down, left or right are part of the same island, but
  diagonal doesn't count. I also keep a second grid that's the same size so
  I know which land I've already been to. Without it, I'd end up counting
  the same island more than once.
  """
 
 
  def __init__(self, grid):
    """Save the map and make a visited grid to go with it.
 
    Parameters
    ----------
    grid : 2d-array
        the map, stored as a list of rows. Each spot is "1" for land or
        "0" for water. The visited grid starts as all "0"s, and a spot
        gets switched to "1" once that land has been checked.
    """
    self.grid = grid
    self.visited = [['0' for x in range(len(grid[0]))] for y in range(len(grid))]
 
 
  def print_grid_visited(self):
    """Print out the map and the visited grid so I can compare them.
    """
    print("Map:")
    print('\n'.join(['\t'.join([str(cell) for cell in row]) for row in self.grid]))
    print("Visited:")
    print('\n'.join(['\t'.join([str(cell) for cell in row]) for row in self.visited]))
 
 
  def count_island(self):
    """Count the islands on the map.
 
    Every square gets checked, one row at a time. If I hit land that
    hasn't been visited, it has to be part of an island I haven't counted
    yet, so the count goes up by one. Then mark_visited_island takes care
    of the rest of that island. Its other squares are already marked by
    the time the loop reaches them, so they just get skipped.
 
    Returns
    -------
    result
        how many islands were found
    """
    result = 0
    for x in range(len(self.grid)):
      for y in range(len(self.grid[0])):
        if self.grid[x][y] == "1" and self.visited[x][y] == "0":
          # Haven't seen this one yet, so it's a new island
          result += 1
          self.mark_visited_island(x, y)
    return result
 
 
  def mark_visited_island(self, x, y):
    """Mark one whole island as visited, using a queue (BFS).
 
    The square I start on gets marked right away. After that I keep taking
    squares off the front of the queue and looking around them. If a
    neighbor is land I haven't been to, it's marked and put at the back of
    the queue. When the queue runs out, that's the whole island.
 
    There are two queues because the starter code had one for the row and
    one for the column. Both get added to and taken from together, so a
    row and its column never get split up.
 
    Parameters
    ----------
    x : integer
        the row I'm starting from
    y : integer
        the column I'm starting from
    """
    queue_x = deque()
    queue_y = deque()
 
    # Mark where I'm starting and get it in line
    self.visited[x][y] = "1"
    queue_x.append(x)
    queue_y.append(y)
 
    # The four directions I can move. Diagonals are left out on purpose
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
 
    while queue_x:
      # Whatever's been waiting the longest comes out first
      current_x = queue_x.popleft()
      current_y = queue_y.popleft()
 
      for move_x, move_y in directions:
        next_x = current_x + move_x
        next_y = current_y + move_y
 
        # Off the edge of the map, nothing to check
        if next_x < 0 or next_x >= len(self.grid):
          continue
        if next_y < 0 or next_y >= len(self.grid[0]):
          continue
 
        # Marking it here instead of later keeps it from going in the queue twice
        if self.grid[next_x][next_y] == "1" and self.visited[next_x][next_y] == "0":
          self.visited[next_x][next_y] = "1"
          queue_x.append(next_x)
          queue_y.append(next_y)
 