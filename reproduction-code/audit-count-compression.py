"""Compare ordered-record and mark-count risk LPs under separate energy caps."""

from itertools import product

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

def solve(mu, prior, R, E, a0, astar, counts):
    K, D = mu.shape
    if counts:
        states = [[cs for cs in product(range(t+1), repeat=D) if sum(cs)<=t] for t in range(R+1)]
    else:
        states = [list(product(range(D+1), repeat=t)) for t in range(R+1)]
    seats = [(t,h) for t in range(R+1) for h in states[t]]
    m = {th:k for k, th in enumerate(seats)}
    e = {th:len(seats)+k for k, th in enumerate(th for th in seats if th[0]<R)}
    weight = {}
    for t,h in seats:
        c = h if counts else [h.count(b+1) for b in range(D)]
        w = prior*(mu**np.asarray(c)).prod(axis=1)
        if w.sum():
            weight[t,h] = w/w.sum()
        else:
            weight[t,h] = prior
    ex = lil_matrix((len(seats),len(seats)+len(e)))
    rhs = np.zeros(len(seats))
    for i in range(len(seats)):
        ex[i, i] = 1
    rhs[0]=1
    ub = lil_matrix((len(e)+R*K,len(seats)+len(e)))
    budgets = np.r_[np.zeros(len(e)),np.full(R*K,E)]
    delta = astar-a0
    for j,((t,h),slot) in enumerate(e.items()):
        occ = m[t,h]
        post = weight[t,h]
        ub[j,slot]=1
        ub[j,occ]=-1
        for i in range(K):
            ub[len(e) + K*t + i, slot] = post[i] / prior[i]
        for b in range(D+1):
            if counts:
                ch = tuple(c+(int(b==i+1)) for i,c in enumerate(h))
            else:
                ch = h+(b,)
            ix = m[t+1,ch]
            if b==0:
                ex[ix,occ] -= 1-a0
                ex[ix,slot] += delta
            else:
                pb = post @ mu[:,b-1]
                ex[ix,occ] -= pb*a0
                ex[ix,slot] -= pb*delta
    objective = np.zeros(len(seats)+len(e))
    for h in states[R]:
        objective[m[R,h]] = 1-weight[R,h].max()
    sol = linprog(objective,A_ub=ub.tocsr(),b_ub=budgets,A_eq=ex.tocsr(),b_eq=rhs,method='highs',bounds=(0,None))
    assert sol.success,sol.message
    spent = (ub @ sol.x)[len(e):].reshape(R,K)
    assert spent.max()<=E+1e-8
    assert np.max(np.abs(ex @ sol.x-rhs))<1e-8
    return sol.fun, spent, len(seats)+len(e)

def main():
    prior = np.array([0.2, 0.3, 0.5])
    examples = (
        np.array([[0.64, 0.29, 0.07], [0.17, 0.57, 0.26], [0.28, 0.13, 0.59]]),
        np.array([[0.75, 0.25, 0.00], [0.25, 0.40, 0.35], [0.00, 0.25, 0.75]]),
    )
    budget = 0.18
    for mark_laws in examples:
        print(f"Zero mark probabilities: {np.any(mark_laws == 0)}")
        for calls in (2, 4, 5):
            full, full_cost, full_size = solve(mark_laws, prior, calls, budget, 0.14, 0.72, False)
            count, count_cost, count_size = solve(mark_laws, prior, calls, budget, 0.14, 0.72, True)
            assert abs(full - count) < 1e-9
            assert max(full_cost.max(), count_cost.max()) <= budget + 1e-9
            print(f"{calls} calls: full {full:.12f}, counts {count:.12f}, variables {full_size}/{count_size}")
        print("Five-call count-state costs by round and hypothesis:")
        print(np.round(count_cost, 8))


if __name__ == "__main__":
    main()
