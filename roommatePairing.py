import math
import random
import copy
import networkx as nx

# initialization

roommate_list = []

# generates random list of roommates, we'll use real data if we can
for i in range(10): # this system will work as long as there are at least 8 roommates in the system
    person = [i] # in the end, i need to make sure to make a list that correlates each index with GTID
    # for now, index functions as GTID, we'll link the two later
    for j in range(4):
        person.append(random.randint(1,10))
    roommate_list.append(person)

def find_preferences(roommate_list, person_idx):
    preferences = []
    for i in range(4):
        preferences += [roommate_list[person_idx][i + 1]]
    return preferences

def find_highest_score(list1):
    highest_score = 0
    highest_score_idx = None
    for i in range(len(list1)):
        score = list1[i][1]
        if score > highest_score:
            highest_score = score
            highest_score_idx = i
    return highest_score_idx

def find_match(roommate_list, person_idx):
    person_preferences = find_preferences(roommate_list, person_idx)
    cand_score_list = []
    for cand_idx in range(len(roommate_list)):
        if cand_idx == person_idx:
            continue
        else:
            score = 0
            cand_preferences = find_preferences(roommate_list, cand_idx)
            for i in range(len(person_preferences)):
                score += 10 - abs(person_preferences[i] - cand_preferences[i])
            cand_score_list.append([cand_idx, score])
    best_cand_scores_idx = [] # gives a list for return, best scores among candidates in order, gives index of candidiate
    while len(cand_score_list) != 0:
        index = find_highest_score(cand_score_list)
        best_cand_scores_idx.append(cand_score_list.pop(index)[0])
    return best_cand_scores_idx

for index in range(len(roommate_list)):
    roommate_list[index].append(find_match(roommate_list, index))

# now we have the automatic rankings done, we can try to create a list of people that can room together

def generate_pairings(roommate_list):
    pairings = []
    for i in range(len(roommate_list)):
        pairings.append([i, []]) # adds a new list for each person, within the list, their is their index and a new list which will include pairings
    for i in range(len(roommate_list)):
        best_pairs = roommate_list[i][5]
        while len(pairings[i][1]) < 7:
            if len(best_pairs) > 5:
                person_index = best_pairs.pop(random.randint(0,5))
            elif len(best_pairs) > 0:
                person_index = best_pairs.pop(0)
            else:
                break
            if len(pairings[person_index][1]) < 7:
                pairings[i][1].append(person_index)
                pairings[person_index][1].append(i)       
    return pairings

def check_pairings(roommate_pairings):
    pair_graph = nx.Graph()
    for i in range(len(roommate_pairings)):
        for j in range(len(roommate_pairings[i][1])):
            pair_graph.add_edge(roommate_pairings[i][0],roommate_pairings[i][1][j])
    matching = nx.max_weight_matching(pair_graph)

    if len(matching) == len(pair_graph.nodes) // 2:
        return True
    else:
        return False

roommate_pairings = generate_pairings(roommate_list)

while not check_pairings(roommate_pairings):
        roommate_pairings = generate_pairings(roommate_list)

# at this point, we can export the data on roommate pairings
# and then import the data from the rankings

# we will import a new list that is formatted in the same way as roommate_pairings
# each item will be a list: [index, [rankings in same order as export]]

roommate_rankings = copy.deepcopy(roommate_pairings) # assign ranks to roommate_rankings

# assign random rankings
for i in range(len(roommate_rankings)):
    for j in range(len(roommate_rankings[i][1])):
        roommate_rankings[i][1][j] = random.randint(1,10) # assign random ranking 1 - 10

# if someone failed to input rankings for a person, we will assign that ranking to the average
tot = 0
count = 0
for i in range(len(roommate_rankings)):
    for j in range(len(roommate_rankings[i][1])):
        if not roommate_rankings[i][1][j] == None:
            tot += roommate_rankings[i][1][j]
            count += 1
average = round(tot / count, 0)
for i in range(len(roommate_rankings)):
    for j in range(len(roommate_rankings[i][1])):
        if roommate_rankings[i][1][j] == None:
            roommate_rankings[i][1][j] = average

# now i need to assign random pairs
# each pair will be a list with the following data:
# [index1, index2, combined_rank]

def find_rank(index1, index2, roommate_pairings, roommate_rankings):
    rank = 0
    for i in range(len(roommate_pairings[index1][1])):
        if roommate_pairings[index1][1][i] == index2:
            rank += roommate_rankings[index1][1][i]
            break
    for i in range(len(roommate_pairings[index2][1])):
        if roommate_pairings[index2][1][i] == index1:
            rank += roommate_rankings[index2][1][i]
            break
    return rank

def make_pairs(roommate_pairings, roommate_rankings):
    pair2_graph = nx.Graph()
    for i in range(len(roommate_pairings)):
        pair2_graph.add_node(roommate_pairings[i][0])
        
    for i in range(len(roommate_pairings)):
        person1 = roommate_pairings[i][0]
        for j in range(len(roommate_pairings[i][1])):
            person2 = roommate_pairings[i][1][j]

            rank = find_rank(
                person1,
                person2,
                roommate_pairings,
                roommate_rankings
            )

            pair2_graph.add_edge(
                person1,
                person2,
                weight = rank
            )
            
    matching = nx.max_weight_matching(pair2_graph, maxcardinality = True, weight = "weight")
    pairs = []
    for pair in matching:
        pairs += [list(pair)]
    return pairs

def add_pair_rank(roommate_pairs, roommate_pairings, roommate_rankings):
    for i in range(len(roommate_pairs)):
        roommate_pairs[i].append(find_rank(roommate_pairs[i][0], roommate_pairs[i][1], roommate_pairings, roommate_rankings))
    return roommate_pairs

def calc_total_rank(roommate_pairs):
    tot = 0
    for i in range(len(roommate_pairs)):
        tot += roommate_pairs[i][2]
    return tot

def complete_pairs(roommate_pairings, roommate_rankings):
    roommate_pairs = make_pairs(roommate_pairings, roommate_rankings)
    # roommate_pairs = add_pair_rank(roommate_pairs, roommate_pairings, roommate_rankings)
    # tot_rank = calc_total_rank(roommate_pairs)
    # return [tot_rank, roommate_pairs]
    return roommate_pairs
    
final_pairs = complete_pairs(roommate_pairings, roommate_rankings) # export this list

print(final_pairs)


