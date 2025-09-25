data = {
    '<s>': { 'I': 2, 'deep': 1 },
    'I': { 'love': 2 },
    'love': { 'NLP': 1, 'deep': 1 },
    'deep': { 'learning': 2 },
    'learning': { '</s>': 1, 'is': 1 },
    'NLP': { '</s>': 1 },
    'is': { 'fun': 1 },
    'fun': { '</s>': 1 },
    'ate': { 'lunch': 6, 'dinner': 3, 'a': 2, 'the': 1 }
}

def prob_sentence(sent):
    words = sent.split()
    prob = 1
    for i in range(len(words)-1):
        prev, nxt = words[i], words[i+1]
        total = sum(data.get(prev,{}).values())
        prob *= data.get(prev,{}).get(nxt,0)/total if total>0 else 0
    return prob

S1 = "<s> I love NLP </s>"
S2 = "<s> I love deep learning </s>"

print("P(S1):", prob_sentence(S1))
print("P(S2):", prob_sentence(S2))

P_noodle_ate = data['ate'].get('noodle',0)/sum(data['ate'].values())
print("P(noodle|ate) MLE:", P_noodle_ate)

V = 10
total_ate = sum(data['ate'].values())
P_noodle_ate_smooth = (0+1)/(total_ate+V)
print("P(noodle|ate) Add-1:", P_noodle_ate_smooth)