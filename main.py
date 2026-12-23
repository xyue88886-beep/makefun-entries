import sys,re
s=sys.stdin.read().strip()
sys.stdout.write(''.join(c*int(n) for c,n in re.findall(r'([a-z])(\d+)',s)))
