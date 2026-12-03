"""Independent AGM asymptotic regression, not an interval certificate."""
import csv
import argparse
import mpmath as mp
import sympy as sp


def symbolic():
    x,z=sp.symbols('x z')
    p=sp.Poly(sp.series((1+8*z+24*z*z)/(1+8*x*z+16*x*z*z),z,0,3).removeO(),z)
    assert sp.expand(p.nth(1)-8*(1-x))==0
    assert sp.expand(p.nth(2)-8*(2*x-1)*(4*x-3))==0
    R=(4*x-1)*(x-1)**2/(2*x-1)**3
    u=-(2*x-1)*(4*x-3)/(x-1)
    d=(2*x-1)/(x-1)
    assert sp.cancel(R*(2*u-2*d)+4*(4*x-1)*(x-1)/(2*x-1))==0
    print('PASS: 3 exact symbolic identities')


def run(dps):
    with mp.workdps(dps):
        a,b,t,p=mp.mpf(1),1/mp.sqrt(2),mp.mpf(1)/4,mp.mpf(1)
        e=[]; q=[]; ts=[]
        for n in range(9):
            q.append((a+b)**2); ts.append(t)
            e.append(q[-1]/(4*t)-mp.pi)
            an=(a+b)/2
            b=mp.sqrt(a*b); t-=p*(a-an)**2; a=an; p*=2
        assert all(v<0 for v in e)
        alpha=[-e[n+1]/(e[n+1]-e[n]) for n in range(8)]
        beta=[-(q[n+1]-4*mp.pi*ts[n+1])/(q[n+1]-q[n]) for n in range(8)]
        rows=[]
        for n in range(7):
            x=2**(n+1)*mp.pi; z=mp.exp(-x)
            B=-8*mp.pi*(x-1); C=8*mp.pi*(2*x-1)*(4*x-3)
            R=(4*x-1)*(x-1)**2/(2*x-1)**3
            F=-4*(4*x-1)*(x-1)/(2*x-1)
            ratio=alpha[n+1]/alpha[n]**2
            br=beta[n+1]/beta[n]**2
            rows.append([n]+[mp.nstr(v,50) for v in (e[n],alpha[n],ratio,(e[n]-B*z)/(C*z*z)-1,(e[n]-B*z-C*z*z)/(x**3*z**3),ratio-R-F*z,(ratio-R-F*z)/(x*x*z*z),br,x*br)])
        return rows


def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--out',default='agm_v1_3_checks.csv'); args=parser.parse_args()
    symbolic(); a=run(2000); b=run(3000)
    assert a==b, 'Precision escalation mismatch'
    print('PASS: all 63 recorded numerical values agree at 50 significant digits (2000 vs 3000 dps)')
    with open(args.out,'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f, lineterminator="\n"); w.writerow(['n','epsilon','alpha','alpha_ratio','second_coefficient_relative_residual','epsilon_remainder_scaled','diagnostic_residual','diagnostic_remainder_scaled','beta_ratio','x_beta_ratio']); w.writerows(b)
    for n in (1,3,6): print('n=%s diagnostic residual=%s; x*beta ratio=%s'%(n,b[n][6],b[n][9]))
    print('PASS: CSV written:',args.out)

if __name__=='__main__': main()
