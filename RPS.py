def player(prev_play, opponent_history=[], play_order={}):
    """
    Predicts the opponent's next move using an N-gram Markov Model with backoff.
    Evaluates sequence lengths from n=3 down to n=1 to eliminate cold-start errors.
    
    Parameters:
        prev_play (str): The last move made by the opponent ('R', 'P', 'S', or '').
        opponent_history (list): Persistent list tracking all past moves of the opponent.
        play_order (dict): Persistent dictionary recording move sequence frequencies.
        
    Returns:
        str: The counter-move to play ('R', 'P', or 'S').
    """
    # 1. Reset state between different matches
    if prev_play == "":
        opponent_history.clear()
        play_order.clear()
        return "R"

    opponent_history.append(prev_play)

    # Move reaction mapping: key = opponent move, value = counter move
    ideal_response = {'R': 'P', 'P': 'S', 'S': 'R'}

    # 2. Record sequence frequencies across multiple lengths (1 to 3)
    for n in range(1, 4):
        if len(opponent_history) > n:
            pattern = "".join(opponent_history[-(n + 1):])
            play_order[pattern] = play_order.get(pattern, 0) + 1

    # 3. Predict next move using backoff (try n=3 down to n=1)
    prediction = None
    for n in range(3, 0, -1):
        if len(opponent_history) >= n:
            last_n_moves = "".join(opponent_history[-n:])
            
            potential_next_plays = [
                last_n_moves + "R",
                last_n_moves + "P",
                last_n_moves + "S"
            ]

            # Aggregate occurrence counts for each potential continuation
            sub_order = {k: play_order.get(k, 0) for k in potential_next_plays}

            # If pattern data exists, pick the most frequent continuation
            if max(sub_order.values()) > 0:
                prediction = max(sub_order, key=sub_order.get)[-1]
                break

    # Fallback to default if no historical pattern is available
    if not prediction:
        prediction = "R"

    # 4. Play the winning counter-move
    return ideal_response[prediction]