def find_best_window(probabilities, threshold):
    best_start = None
    best_end = None

    current_start = None

    for index, probability in enumerate(probabilities):
        if probability <= threshold:
            if current_start is None:
                current_start = index
        else:
            if current_start is not None:
                if best_start is None or index - current_start > best_end - best_start:
                    best_start = current_start
                    best_end = index

                current_start = None

    if current_start is not None:
        end = len(probabilities)

        if best_start is None or end - current_start > best_end - best_start:
            best_start = current_start
            best_end = end

    if best_start is None:
        return None

    return best_start, best_end