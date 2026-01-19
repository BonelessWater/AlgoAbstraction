males = {
    'ben': ['shirley', 'jessica', 'rose'], 
    'tyler': ['jessica', 'rose', 'shirley'],
    'dom': ['shirley', 'rose', 'jessica']
}

females = {
    'shirley': ['tyler', 'ben', 'dom'],
    'rose': ['dom', 'ben', 'tyler'],
    'jessica': ['dom', 'tyler', 'ben']
}

male_centered = True

unmatched = list(males.keys())

matches = { 
    # female name: (male name, how much the female prefers this man)
}

while len(unmatched) > 0:
    curr = unmatched.pop()

    # find the male's preferences
    preferences = males[curr]
    print(preferences)

    for i, female in enumerate(preferences):
        # neither are matched -> take
        if female not in matches:
            matches[female] = (curr, females[female].index(curr))
            break
        
        # female is matched -> 
        else:
        #       take if woman prefers this man
            matched_male_preference = matches[female][1]
            if matched_male_preference > females[female].index(curr):
                matches[female] = (curr, females[female].index(curr))
                break
        #       dont take if woman doesnt prefer this
            else:
                unmatched.insert(0, curr)

from pprint import pprint
pprint(matches)





