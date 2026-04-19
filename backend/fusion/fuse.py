def verdict(s):
    if s >= 0.70: return "FAKE"
    if s >= 0.40: return "SUSPICIOUS"
    return "AUTHENTIC"

def fuse(v_score: float, a_score: float, v_conf=1.0, a_conf=1.0):
    if v_score is None: return a_score, verdict(a_score)
    if a_score is None: return v_score, verdict(v_score)
    
    wv, wa, wc = 0.55, 0.35, 0.10
    total = wv + wa
    wv, wa = wv/total * 0.9, wa/total * 0.9
    penalty = wc * abs(v_score - a_score)
    final = wv * v_score + wa * a_score + penalty
    final = min(final, 1.0)
    
    return final, verdict(final)
