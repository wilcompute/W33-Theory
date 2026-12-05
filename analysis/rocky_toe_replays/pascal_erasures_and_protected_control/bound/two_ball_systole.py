"""Integer lower bound on logical weight from two-ball erasure and quotient-link defect."""
import json

def certificate(m):
    assert m>=4
    N=1<<m
    T=2*N-1
    cap=N-6
    # e<cap implies every exterior site has at least one private lower check
    # after excluding six possible intrusions from the balls and e-1 outside.
    # The saturated e=cap case is excluded separately by the top argument.
    for delta in range(2*N):
        s=T+delta
        D=((N//2-1)*delta)//(N//4)
        # Exact strict comparison with E[e] < cap+1; no floating arithmetic.
        num=D*(D-1); den=s-1
        # Odd handshake parity forces one vertex degree less than D, giving
        # a strict improvement if D>=2 and the crude bound is exactly integral.
        exact_ok=num<(cap+1)*den or (num==(cap+1)*den and D>=2 and s*D%2==1)
        if not exact_ok:
            return dict(m=m,first_weight_not_excluded=s,last_excluded_weight=s-1,
                        single_cycle_girth=T,exterior_site_cap=cap)

assert [certificate(m)["first_weight_not_excluded"] for m in (4,5,6)]==[45,90,181]

if __name__=="__main__":
    print(json.dumps([certificate(m) for m in range(4,11)],indent=2))
