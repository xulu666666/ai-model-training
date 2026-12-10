def edit_distance(a,b):
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur=[i]
        for j,y in enumerate(b,1): cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
        prev=cur
    return prev[-1]
def cer(predictions,references):
    return sum(edit_distance(p,r) for p,r in zip(predictions,references))/max(sum(map(len,references)),1)
def exact_match(predictions,references):
    return sum(p==r for p,r in zip(predictions,references))/max(len(references),1)
