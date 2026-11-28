class TreasureHunterClass:
    """Finds the most treasures the hunters on a map can pick up.

    Each hunter gets one treasure max, and only if it's within k spots.
    """

    def __init__(self):
        """Nothing to store, everything gets passed into hunt_treasure.
        """
        pass

    
    def hunt_treasure(self, arr, n, k): 
        """Pair hunters with treasures left to right and count the pairs.

        Parameters
        ----------
        arr : list
            the map, 'H' for a hunter and 'T' for a treasure
        n : int
            length of the map
        k : int
            how far a hunter can reach

        Returns
        -------
        int
            how many treasures got found
        """
        # Assuming the map only has H and T in it, so anything
        # that isn't a hunter I'm counting as a treasure
        hunters = []
        treasures = []
        for spot in range(n):
            if arr[spot] == 'H':
                hunters.append(spot)
            else:
                treasures.append(spot)

        found = 0
        h = 0
        t = 0

        while h < len(hunters) and t < len(treasures):
            if abs(hunters[h] - treasures[t]) <= k:
                found += 1
                h += 1
                t += 1
            # If they're too far apart, whichever one is further left gets
            # skipped. Everything after it is even further right, so it
            # was never going to get paired anyway.
            elif treasures[t] < hunters[h]:
                t += 1
            else:
                h += 1

        return found