import math

def alphabeta(depth, nodeIndex, isMax, scores, height, alpha, beta):
    
    if depth == height:
        return scores[nodeIndex]
    
    if isMax:
        best = -math.inf
        
        for i in range(2):
            value = alphabeta(depth+1, nodeIndex*2+i, False,
                              scores, height, alpha, beta)
            best = max(best, value)
            alpha = max(alpha, best)
            
            if beta <= alpha:
                break
        
        return best
    
    else:
        best = math.inf
        
        for i in range(2):
            value = alphabeta(depth+1, nodeIndex*2+i, True,
                              scores, height, alpha, beta)
            best = min(best, value)
            beta = min(beta, best)
            
            if beta <= alpha:
                break
        
        return best


scores = [3, 5, 6, 9, 1, 2, 0, -1]

height = int(math.log2(len(scores)))

result = alphabeta(0, 0, True, scores, height, -math.inf, math.inf)

print("Optimal value using Alpha-Beta Pruning =", result)
