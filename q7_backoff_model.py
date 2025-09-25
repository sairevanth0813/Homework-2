counts = {
    ("I","like"):2,
    ("You","like"):1,
    ("like","cats"):2,
    ("like","dogs"):1,
    ("cats","</s>"):2,
    ("dogs","</s>"):1
}

P_cats_I_like = counts.get(("like","cats"),0)/sum(v for (x,y),v in counts.items() if x=="like")
P_dogs_like = counts.get(("like","dogs"),0)/sum(v for (x,y),v in counts.items() if x=="like")

print("P(cats|I,like):", P_cats_I_like)
print("P(dogs|You,like) via backoff:", P_dogs_like)