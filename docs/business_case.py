"""Business case arithmetic. Every input is a source or marked estimate in one-pager.md."""
INR=5.52/0.06                 # Bolna price page lists both
wage=23500; load=1.5; hours=176; busy=.65; handle=6   # last four are estimates
human=wage*load/(hours*busy)/60*handle
done=0.138*INR                # measured: 2m19s new-claim web call
handed=0.06*INR               # one minute at the listed rate
print(f'human Rs {human:.1f}  AI finished Rs {done:.1f}  AI handed over Rs {handed:.1f}')
for n,calls,share in(('low',25000,.30),('middle',50000,.50),('high',75000,.65)):
    s=calls*(share*(human-done)-(1-share)*handed)
    print(n,calls,share,f'saving Rs {s:,.0f}/month  payback {800000/s:.1f} months')
print('break-even share',f'{handed/(human-done+handed):.0%}')
