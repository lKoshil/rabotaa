def next_department(papers, k):
    cycle = sum(papers)
    k %= cycle
    for i, needed in enumerate(papers):
        if k < needed: return i
        k -= needed
