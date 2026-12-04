class LCSClass:
    """Figures out how long the longest common subsequence is between two strings.

    The letters have to stay in order but don't have to be right next to
    each other. Like "adf" still counts as being in "abcdef".
    """

    def __init__(self):
        """Nothing to set up, both strings just get passed into find.
        """
        pass

    
    def find(self, x, y): 
        """Go through the LCS grid from Grokking, but only keep two rows.

        I noticed each row only ever looks at the row right above it, so
        I don't really need the whole grid. It's the same thing I did in
        HOS09 when I cut fib_dp2 down to just two variables.

        Parameters
        ----------
        x : str
            the string I'm searching through
        y : str
            the string that might be hiding inside x

        Returns
        -------
        int
            how long the longest common subsequence is
        """
        # Starting row is all zeros since I haven't used any letters from x yet.
        # The extra spot up front is for when no letters from y are used either.
        prev_row = [0] * (len(y) + 1)

        for letter_x in x:
            cell = [0] * (len(y) + 1)
            for j in range(1, len(y) + 1):
                if letter_x == y[j - 1]:
                    # same letter, so diagonal + 1
                    cell[j] = prev_row[j - 1] + 1
                else:
                    # not the same, take whichever is bigger, above or left
                    cell[j] = max(prev_row[j], cell[j - 1])
            # done with the old row, this one becomes the one above
            prev_row = cell

        return prev_row[len(y)]