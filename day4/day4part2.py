s = ''.join(open('input').read().split())

for i in range(len(s)):

    # Define test string and slice length
    test_str = s[0:i+1]
    slice_len = len(test_str)

    # Pad input string to allow test string to match beyond end of the original string
    add_chars = len(s) % slice_len
    if add_chars > 0:
        match_string_full = s + s[:add_chars]
    else:
        match_string_full = s

    # Until a match is proven to be impossible, compare the test string to each subsequent slice of equal length in the
    # full input string
    match_possible = True
    for n in range(len(match_string_full) // slice_len):
        if not match_possible:
            break
        if n == 0:
            continue

        # Find next slice to match against
        slice_to_match = match_string_full[n * slice_len:(n * slice_len) + slice_len]

        # Compare each character of the test string to each character of the slice
        for x in range(len(test_str)):
            if test_str[x] == slice_to_match[x]:
                continue
            if slice_to_match[x] == '?':
                continue
            # If test string character is a ? but slice character has a real character, update test string to replace
            # the ? with the real character and continue
            if test_str[x] == '?' and slice_to_match[x] != '?':
                test_str_copy = list(test_str)
                test_str_copy[x] = slice_to_match[x]
                test_str = ''.join(test_str_copy)
                continue
            # Match impossible if reached - break and test with next slice length
            else:
                match_possible = False
                break

    # If match has not been proven impossible by now, it's a working match
    if match_possible:
        print(len(test_str))
        exit()