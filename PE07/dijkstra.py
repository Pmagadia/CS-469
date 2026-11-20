class DijkstraClass:
  """Finds the cheapest path from 's' (start) to 'f' (finish).

  The graph is a hash map, so graph['s']['a'] = 6 means it costs 6 to go
  from s to a. While it runs I keep track of the cheapest cost I've found
  to each node, which node I came from, and which nodes are done.
  """

  def __init__(self, graph):
    """Save the graph and start with empty tables.

    Parameters
    ----------
    graph : hash graph map
        each node points to its neighbors and how much each edge costs
    """
    #graph to be compute shortest path
    self.graph = graph

    #define infinity to be used through out class
    self.infinity = float("inf")

    # define known/computed costs to node
    self.costs = {}

    # define parts of each node in the beginning or at each moment
    self.parents = {}

    # used if this node have been processed
    self.processed = []



  def initial_costs_parents(self):
      """Set up the costs and parents before the search starts.

      Right away I only know the edges coming out of 's'. Those neighbors
      get their real cost and 's' as the parent. Everything else is set
      to infinity with no parent since I can't get there yet. I leave 's'
      out because it's the starting point.
      """
      # This loop has to come first. I had these two backwards once and
      # both graphs said "No path to finish" with no error at all, because
      # the infinity loop ran second and wiped out a and b
      for node in self.graph:
        if node == 's':
          continue
        self.costs[node] = self.infinity
        self.parents[node] = None

      # Then fill in the ones s can reach directly
      for neighbor, cost in self.graph['s'].items():
        self.costs[neighbor] = cost
        self.parents[neighbor] = 's'


  def find_shorted_path(self):
      """Go through the graph and keep the cheapest cost to every node.

      I pick the cheapest node that's not done yet and check its
      neighbors. If going through it is cheaper than what a neighbor
      already has, I lower that cost and change the parent. Then the node
      is marked done, and I repeat until nothing reachable is left.
      """
      node = self.find_lowest_cost_node(self.costs)

      while node is not None:
        cost = self.costs[node]

        for neighbor, edge_cost in self.graph[node].items():
          # skip anything pointing back to s, it's not in costs
          if neighbor not in self.costs:
            continue
          new_cost = cost + edge_cost
          if new_cost < self.costs[neighbor]:
            # cheaper this way, so save it and where it came from.
            # Leaving out the parent line crashed print_path with
            # KeyError: None since f never got a real parent
            self.costs[neighbor] = new_cost
            self.parents[neighbor] = node

        # Without this the program just hung after "path for graph_one:".
        # It kept grabbing b as the cheapest node forever until I hit Ctrl+C
        self.processed.append(node)
        node = self.find_lowest_cost_node(self.costs)


  def find_lowest_cost_node(self, costs):
      """Find the cheapest node that isn't processed yet.

      Nodes still at infinity get skipped since I can't reach them. When
      nothing is left this returns None, which is what ends the search.

      Parameters
      ----------
      costs : dict
          cheapest cost found so far for each node

      Returns
      -------
      lowest_cost_node
          the cheapest unprocessed node, or None if there isn't one
      """
      lowest_cost = self.infinity
      lowest_cost_node = None

      for node in costs:
        if costs[node] < lowest_cost and node not in self.processed:
          lowest_cost = costs[node]
          lowest_cost_node = node
      return lowest_cost_node

  def print_path(self):
      """Print the path from 's' to 'f', or say there isn't one.

      If 'f' is still infinity, nothing ever got to it. If not, I walk the
      parents back from 'f' to 's' and flip the list so it reads in order.
      """
      if self.costs.get('f', self.infinity) == self.infinity:
        print("No path to finish")
        return

      path=[]
      node = 'f'
      while node != 's':
        path.append(node)
        node = self.parents[node]
      path.append('s')
      path.reverse()
      print(path)