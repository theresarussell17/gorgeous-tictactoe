"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Default to None so when the game has ended, we aren't suggesting a move
    whoseturn = None

    # Checking for game in progress
    if terminal(board) == False:
        # Choose X when the board counts are equal, otherwise it's O turn.
        # Will return X as the default starter because 0==0
        x_count = 0
        o_count = 0
        for i in range(len(board)):
            x_count = x_count + board[i].count(X)
            o_count = o_count + board[i].count(O)
        if x_count == o_count:
            whoseturn = X
        else:
            whoseturn = O

    return whoseturn


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    # create empty set; we can return this when the game has ended since there would be no remaining actions.. ha!
    actionset = set()

    # look at board for possible actions
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == EMPTY:
                # for every empty space, add it to the set of possible actions
                action = (i, j)
                actionset.add(action)

    return actionset


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    # check if the location is already taken
    if board[action[0]][action[1]] != EMPTY or action not in actions(board):
        raise Exception("Invalid action")
    else:
        # Making a deep copy since we have list of lists and
        # we want the original board to remain unchanged
        newboard = copy.deepcopy(board)
        # fill the board with the proposed move for current player
        newboard[action[0]][action[1]] = player(board)
    return newboard


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    whowon = None
    boardColumn = []
    boardDiagonalR = []
    boardDiagonalL = []

    # check the board for 3 in a row for either X or O
    for i in range(len(board)):
        # Check the current row for a win state
        boardrow = board[i]
        if boardrow == [X, X, X]:
            whowon = X
            break
        if boardrow == [O, O, O]:
            whowon = O
            break

        # get the diagonal values
        boardDiagonalR.append(board[i][i])
        boardDiagonalL.append(board[i][2-i])

        # check the columns and left diagonal scenarios
        for j in range(len(board[i])):
            boardColumn.append(board[j][i])
        # Check each column as they complete
        if boardColumn == [X, X, X]:
            whowon = X
            break
        if boardColumn == [O, O, O]:
            whowon = O
            break
        boardColumn = []

    # i for loop is done, so we check our right diagonal scenario
    if boardDiagonalR == [X, X, X] or boardDiagonalL == [X, X, X]:
        whowon = X
    if boardDiagonalR == [O, O, O] or boardDiagonalL == [O, O, O]:
        whowon = O

    return whowon


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # Check for a winner condition or if there are 0 actions left to take
    if ((winner(board) != None) or (len(actions(board)) == 0)):
        return True
    return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X:
        return 1
    elif winner(board) == O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    maybeaction = set()
    blockaction = set()
    lastaction = set()
    chosen_action = None
    resultboardlist = []

    # The game is in play
    if terminal(board) == False:
        # get the actions available
        actionset = actions(board)
        if len(actionset) == 1:
            chosen_action = actionset.pop()
        else:
            while actionset:
                action = actionset.pop()
                resultboard = result(board, action)
                if winner(resultboard) == player(board):
                    # found the winner
                    chosen_action = action
                    break
                else:
                    # does opponent win?
                    actionset_opp = actions(resultboard)
                    while actionset_opp:
                        action_opp = actionset_opp.pop()
                        if action_opp in blockaction:
                            continue
                        resultboard_opp = result(resultboard, action_opp)
                        if winner(resultboard_opp) == player(resultboard):
                            # prioritize blocks
                            blockaction.add(action_opp)
                        resultboardlist.append(resultboard_opp)
                    # no wins, no blocks, now figure out best next move to achieve a win
                    if len(blockaction) == 0 and len(resultboardlist) > 0:
                        while resultboardlist:
                            # these are all the possible scenarios, lets see if there is one we win
                            resultboard_opp = resultboardlist.pop()
                            actionset_next = actions(resultboard_opp)
                            while actionset_next:
                                action_next = actionset_next.pop()
                                if action_next in maybeaction:
                                    continue
                                resultboard_next = result(resultboard_opp, action_next)
                                if winner(resultboard_next) == player(board):
                                    maybeaction.add(action)
                    else:
                        lastaction.add(action)
            # when we don't have a chosen action, then we choose a block first, when a maybe
            if chosen_action == None:
                if len(blockaction) > 0:
                    # if we can't win, block them!
                    chosen_action = blockaction.pop()
                elif len(maybeaction) > 0:
                    # hopefully this is the best next move to win
                    chosen_action = maybeaction.pop()
                elif len(lastaction) > 0:
                    # last resort, take the move
                    chosen_action = lastaction.pop()
                else:
                    chosen_action = action

    return chosen_action
