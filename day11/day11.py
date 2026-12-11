acc = 2026
for instr in open('real.input.txt','r').read().split('\n'):
    instr = instr.replace('acc = ', '')
    pts = instr.split(' if acc ')
    stmt = pts[0].strip()

    doit = True
    if len(pts) > 1:
        cond = pts[-1]
        if '>' in cond:
            k = int(cond.replace('> ', ''))
            doit = acc > k
        elif '<' in cond:
            k = int(cond.replace('< ', ''))
            doit = acc < k

    if doit:
        if stmt.startswith('acc +'):
            n = int(stmt.split(' + ')[-1])
            acc += n
        else:
            n = int(stmt.split(' - ')[0])
            acc = (n - acc)

print(acc)


