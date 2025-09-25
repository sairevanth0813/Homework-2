from collections import defaultdict

corpus = [
    ["<s>","I","love","NLP","</s>"],
    ["<s>","I","love","deep","learning","</s>"],
    ["<s>","deep","learning","is","fun","</s>"]
]

unigram_counts = defaultdict(int)
bigram_counts = defaultdict(int)

for sent in corpus:
    for i,w in enumerate(sent):
        unigram_counts[w]+=1
        if i<len(sent)-1:
            bigram_counts[(w,sent[i+1])]+=1

def bigram_prob(w1,w2):
    return bigram_counts[(w1,w2)]/unigram_counts[w1]

def sentence_prob(sent):
    prob=1
    for i in range(len(sent)-1):
        prob*=bigram_prob(sent[i],sent[i+1])
    return prob

S1 = ["<s>","I","love","NLP","</s>"]
S2 = ["<s>","I","love","deep","learning","</s>"]

print("P(S1):", sentence_prob(S1))
print("P(S2):", sentence_prob(S2))
print("Preferred:", "S1" if sentence_prob(S1)>sentence_prob(S2) else "S2")